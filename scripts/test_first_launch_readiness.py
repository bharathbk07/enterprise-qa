import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from first_launch_readiness import preview
from application_knowledge import fingerprint
from agent_workflow import graph

class FirstLaunchTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name).resolve()
        (self.root/"application.json").write_text('{"application_id":"new-app"}')
        (self.root/"observation.json").write_text('{"observed":180}')
        (self.root/"decision.json").write_text('{"synthetic_owner_decision":"confirmed test criterion"}')
        self.record={"schema_version":"1.0","application_id":"new-app","environment":"test","revision":"r1","documents":{"business_requirements":"missing","nfr":"missing"},"checks":[]}
    def ev(self,name):return [{"path":name,"sha256":fingerprint(self.root,name)}]
    def metric(self,**kw):return {"metric":"p95","unit":"ms","value":180,"window":"10 minutes","workload":"approved profile A",**kw}
    def check(self,confirmed=True):
        row={"check_id":"latency","criterion_state":"confirmed" if confirmed else "proposed","criterion":"candidate latency target","assessment":"verified","evidence":self.ev("observation.json"),
             "threshold":dict(self.metric(),operator="<="),"measurement":self.metric()}
        if confirmed:row["decision"]={"owner_role":"synthetic product owner","summary":"fixture target confirmation","evidence":self.ev("decision.json")}
        return row
    def run_preview(self):return preview(self.root,"test","r1",self.record)
    def test_empty_inputs_do_not_invent_nfr_or_authority(self):
        r=preview(self.root,"test","r1")
        self.assertEqual(r["first_launch_status"],"blocked-or-unverified")
        self.assertFalse(r["release_authorized"]);self.assertEqual(len(r["checks"]),16)
        self.assertTrue(all(c["threshold"] is None for c in r["checks"]))
        self.assertLessEqual(len(r["owner_decision_groups"]),3)
    def test_proposed_and_confirmed_numeric_different(self):
        self.record["checks"]=[self.check(False)]
        r=self.run_preview();v=next(c for c in r["checks"] if c["check_id"]=="latency")
        self.assertEqual(v["comparison"],"provisional-only");self.assertEqual(v["result"],"criterion-unconfirmed")
        self.record["checks"]=[self.check()]
        v=next(c for c in self.run_preview()["checks"] if c["check_id"]=="latency")
        self.assertEqual(v["result"],"evidence-ready")
        self.record["checks"][0]["measurement"]["value"]=250
        v=next(c for c in self.run_preview()["checks"] if c["check_id"]=="latency")
        self.assertEqual(v["result"],"failed")
    def test_mismatched_measurement_scope_and_changed_source(self):
        self.record["checks"]=[self.check()]
        self.record["checks"][0]["measurement"]["workload"]="other"
        v=next(c for c in self.run_preview()["checks"] if c["check_id"]=="latency")
        self.assertEqual(v["comparison"],"incomparable");self.assertEqual(v["result"],"measurement-unverified")
        self.record["checks"]=[self.check()]
        (self.root/"observation.json").write_text("changed")
        v=next(c for c in self.run_preview()["checks"] if c["check_id"]=="latency")
        self.assertEqual(v["result"],"stale-evidence")
    def test_confirmation_cannot_be_invented_and_mandatory_cannot_exclude(self):
        row=self.check();row.pop("decision");self.record["checks"]=[row]
        with self.assertRaisesRegex(ValueError,"accountable decision"):self.run_preview()
        row=self.check();row["assessment"]="not-applicable";row.pop("measurement");row["reason"]="skip";self.record["checks"]=[row]
        with self.assertRaisesRegex(ValueError,"Mandatory"):self.run_preview()
    def test_wrong_scope_and_invalid_threshold(self):
        self.record["revision"]="other"
        with self.assertRaisesRegex(ValueError,"exact application"):self.run_preview()
        self.record["revision"]="r1";row=self.check();row["threshold"]["value"]=True;self.record["checks"]=[row]
        with self.assertRaisesRegex(ValueError,"finite"):self.run_preview()
    def test_ready_checks_without_actual_coverage_do_not_certify_launch(self):
        self.record["checks"]=[{"check_id":"critical-journeys","criterion_state":"confirmed","criterion":"critical journey","assessment":"verified","evidence":self.ev("observation.json"),"decision":{"owner_role":"owner","summary":"synthetic","evidence":self.ev("decision.json")}}]
        r=self.run_preview()
        self.assertFalse(r["release_authorized"])
        self.assertTrue(any(b["check_id"]=="requirement-coverage" for b in r["blocking_gaps"]))
    def test_first_launch_routes_no_active_effects(self):
        stages=graph({"application_id":"new-app","environment":"test","revision":"r1","work_id":"first","objective":"first launch, missing docs","intent":"first-launch","scope":"offline-artifact","capabilities":{"workspace":"unavailable"}})
        self.assertEqual([s["id"] for s in stages],["discovery","knowledge","functional","workload","risk","readiness","report"])
        self.assertTrue(all(s["activity"] in ("inspect","plan","analyze") for s in stages))
        self.assertEqual(stages[1]["after"],["discovery"])
        self.assertIsNone(stages[0]["capability"])
    def test_actual_missing_document_fixture(self):
        script=Path(__file__).resolve().parents[1]/"examples/first_launch_lab.py"
        r=subprocess.run([sys.executable,"-B",str(script),"--output-dir",str(self.root/"demo")],capture_output=True,encoding="utf-8",timeout=80)
        self.assertEqual(r.returncode,0,r.stderr)
        result=json.loads(r.stdout)
        self.assertEqual(result["developer_test_counts"]["failed"],1)
        self.assertEqual(result["observed_health_sample_count"],8)
        self.assertEqual(result["first_launch_status"],"blocked-or-unverified")
