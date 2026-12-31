import json, tempfile, unittest, subprocess, sys
from pathlib import Path
from functional_coverage import analyze
from application_knowledge import scope, load, digest, propose, apply

class FunctionalCoverageTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name).resolve()
        self.write("application.json",{"application_id":"demo"})
        self.write("source.json",{"rule":"Total equals quantity times price"})
        (self.root/"log.txt").write_text("synthetic evidence")
        self.nodes=[{"id":n,"type":t,"label":n} for n,t in [("rule","requirement"),("case","test-case"),("api","endpoint"),("unknown","requirement")]]
    def write(self,p,doc):
        f=self.root/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(doc));return f
    def claim(self,s,p,v,edge=False,state="validated",revision="r1"):
        return {"subject":s,"predicate":p,("object" if edge else "value"):v,"state":state,"revision":revision,"environment":"test","source_role":"qa-test-design","observed_at":"2026-12-31T12:00:00Z","evidence":["source.json"]}
    def graph(self,extra=(),binding=True):
        root,app=scope(self.root)
        claims=[self.claim("rule","acceptance","total multiplies quantity"),self.claim("unknown","acceptance","pending",state="suspected"),self.claim("case","covers","rule",True),self.claim("case","exercises","api",True)]
        if binding:claims.append(self.claim("case","automation-binding",json.dumps({"runner":"unittest","kind":"automated-unit","test_id":"T.test"})))
        b={"application_id":app,"expected_graph_digest":digest(load(root,app)),"nodes":self.nodes,"claims":claims+list(extra)}
        apply(root,app,b,propose(root,app,load(root,app),b)[1]["graph_digest"])
    def native(self,status="passed",revision="r1",run_id="n1",attempts=None):
        rec={"schema_version":"1.0","application_id":"demo","environment":"test","revision":revision,"run_id":run_id,"runner":"unittest","working_directory":"fixture","command":["python","-m","unittest"],"execution_kind":"automated-unit","started_at":"2026-12-31T12:00:00Z","ended_at":"2026-12-31T12:01:00Z","runner_exit_code":1 if status=="failed" else 0,"status":status,"report_references":["log.txt"],"limitations":[],"tests":[{"test_id":"T.test","status":status,"attempts":[{"status":s,"evidence_references":["log.txt"]} for s in (attempts or [status])]}]}
        ref=run_id+".json";self.write(ref,rec);return ref
    def test_requirement_denominators_and_regression(self):
        self.graph();result=analyze(self.root,"test","r1",[self.native()],changed=["api"])
        self.assertEqual(result["summary"],{"scoped_requirement_inventory":2,"unresolved_acceptance":1,"no_verified_case_links":1,"manual_passed_selected_cases":0,"automation_passed_selected_cases":1})
        self.assertEqual(result["regression_preview"]["case_ids"],["case"])
        self.assertTrue(result["regression_preview"]["review_required"])
    def test_failure_not_erased_by_another_run(self):
        self.graph();result=analyze(self.root,"test","r1",[self.native("failed",attempts=["failed","passed"]),self.native(run_id="n2")])
        self.assertEqual(result["cases"][0]["automation"]["status"],"failed")
        self.assertEqual(result["summary"]["automation_passed_selected_cases"],0)
    def test_wrong_revision_and_invalid_result_rejected(self):
        self.graph()
        with self.assertRaisesRegex(ValueError,"outside selected"):analyze(self.root,"test","r1",[self.native(revision="r2")])
        rec=self.native(attempts=["failed","passed"])
        with self.assertRaisesRegex(ValueError,"Invalid native run"):analyze(self.root,"test","r1",[rec])
    def test_changed_evidence_removes_confirmed_links(self):
        self.graph();(self.root/"source.json").write_text("changed")
        result=analyze(self.root,"test","r1",[self.native()])
        self.assertEqual(result["summary"]["automation_passed_selected_cases"],0)
        self.assertTrue(result["unusable_claim_ids"])
    def test_manual_requires_current_case_version(self):
        b={"flow_id":"FLOW-1","flow_version":1,"case_id":"C-1","case_version":1}
        self.graph([self.claim("case","manual-binding",json.dumps(b))])
        self.write("flows/index.json",{"flows":[{"id":"FLOW-1","version":1}]})
        self.write("cases/index.json",{"cases":[{**b,"status":"active"}]})
        self.write("manual.json",{"schema_version":"1.0","application_id":"demo","environment":"test","revision":"r1","run_id":"m1","cases":[{**b,"execution_kind":"manual-api","attempts":[{"status":"passed","started_at":"2026-12-31T12:00:00Z","ended_at":"2026-12-31T12:01:00Z","evidence":["log.txt"]}]}]})
        self.assertEqual(analyze(self.root,"test","r1",manual_refs=["manual.json"])["summary"]["manual_passed_selected_cases"],1)
        self.write("cases/index.json",{"cases":[{**b,"case_version":2,"status":"active"}]})
        self.assertEqual(analyze(self.root,"test","r1",manual_refs=["manual.json"])["summary"]["manual_passed_selected_cases"],0)
    def test_no_mapping_no_attribution(self):
        self.graph(binding=False)
        self.assertEqual(analyze(self.root,"test","r1",[self.native()])["summary"]["automation_passed_selected_cases"],0)
    def test_actual_fixture(self):
        script=Path(__file__).resolve().parents[1]/"examples/functional_coverage_smoke.py"
        r=subprocess.run([sys.executable,"-B",str(script),"--output-dir",str(self.root/"fixture")],capture_output=True,text=True,timeout=40)
        self.assertEqual(r.returncode,0,r.stderr)
        result=json.loads(r.stdout)
        self.assertEqual(result["baseline"]["summary"]["automation_passed_selected_cases"],1)
        self.assertEqual(result["retest"]["summary"]["automation_passed_selected_cases"],2)
