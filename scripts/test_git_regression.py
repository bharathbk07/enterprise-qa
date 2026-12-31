import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from git_regression import preview,changes
from application_knowledge import scope,load,digest,propose,apply
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"examples"))
from git_regression_lab import git,commit

class GitRegressionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.output=Path(self.tmp.name).resolve()
        self.repo=self.output/"repo";self.repo.mkdir();self.root=self.output/"qa";self.root.mkdir()
        git(self.repo,"init","-q")
        (self.repo/"price.txt").write_text("base");(self.repo/"auth.txt").write_text("unchanged");(self.repo/"orphan.txt").write_text("no tests")
        self.base=commit(self.repo,"Baseline")
        (self.root/"application.json").write_text('{"application_id":"demo"}')
        (self.root/"source.json").write_text('{"confirmed":"rules and exact source mappings"}')
        self.nodes=[{"id":n,"type":t,"label":n} for n,t in [("price-file","artifact"),("orphan-file","artifact"),("auth-file","artifact"),("price","service"),("auth","service"),("price-rule","requirement"),("auth-rule","requirement"),("p-unit","test-case"),("p-ui","test-case"),("a-case","test-case")]]
        def c(s,p,v,edge=False):
            return {"subject":s,"predicate":p,("object" if edge else "value"):v,"environment":"test","revision":self.base,"state":"validated","source_role":"qa-test-design","observed_at":"2026-12-31T00:00:00Z","evidence":["source.json"]}
        self.claims=[c("price-file","source-path","price.txt"),c("auth-file","source-path","auth.txt"),c("orphan-file","source-path","orphan.txt"),c("price","uses","price-file",True),c("auth","uses","auth-file",True),c("price-rule","acceptance","Price expected"),c("auth-rule","acceptance","Auth expected"),c("p-unit","covers","price-rule",True),c("p-ui","covers","price-rule",True),c("a-case","covers","auth-rule",True),c("p-unit","exercises","price",True),c("a-case","exercises","auth",True)]
        root,app=scope(self.root);b={"application_id":app,"expected_graph_digest":digest(load(root,app)),"nodes":self.nodes,"claims":self.claims}
        apply(root,app,b,propose(root,app,load(root,app),b)[1]["graph_digest"])
    def modify(self):
        (self.repo/"price.txt").write_text("fixed");return commit(self.repo,"Pricing fixed")
    def test_actual_commit_delta_and_shared_rule_selection(self):
        head=self.modify();r=preview(self.repo,self.root,"test",self.base,head)
        self.assertEqual(r["selection_mode"],"targeted-review")
        self.assertEqual(r["candidate_case_ids"],["p-ui","p-unit"])
        self.assertEqual(r["impacted_requirement_ids"],["price-rule"])
        self.assertEqual(r["head_evidence_status"],"not-assessed")
    def test_unmapped_and_stale_evidence_broadens(self):
        head=self.modify();(self.repo/"unknown file.txt").write_text("new");new=commit(self.repo,"Unknown")
        before=preview(self.repo,self.root,"test",self.base,new)
        self.assertEqual(before["selection_mode"],"broad-review");self.assertIn("unknown file.txt",before["unmapped_paths"])
        self.assertEqual(set(before["candidate_case_ids"]),{"p-ui","p-unit","a-case"})
        (self.root/"source.json").write_text("changed")
        stale=preview(self.repo,self.root,"test",self.base,head)
        self.assertEqual(stale["selection_mode"],"broad-review");self.assertFalse(stale["targeted_case_ids"])
    def test_mapped_file_without_tests_requires_broad_review(self):
        (self.repo/"price.txt").write_text("fixed");(self.repo/"orphan.txt").write_text("changed")
        head=commit(self.repo,"Multiple mapped files")
        r=preview(self.repo,self.root,"test",self.base,head)
        self.assertEqual(r["selection_mode"],"broad-review")
        self.assertEqual(r["mapped_nodes_without_case_link"],["orphan-file"])
        self.assertEqual(set(r["candidate_case_ids"]),{"p-ui","p-unit","a-case"})
    def test_rename_and_uncommitted_edits(self):
        (self.repo/"price.txt").rename(self.repo/"renamed-price.txt");head=commit(self.repo,"Rename")
        r=preview(self.repo,self.root,"test",self.base,head)
        self.assertEqual(r["selection_mode"],"broad-review");self.assertIn("renamed-price.txt",r["unmapped_paths"])
        (self.repo/"auth.txt").write_text("uncommitted")
        self.assertEqual(changes(self.repo,head,head),[])
    def test_wrong_and_unrelated_baseline_rejected(self):
        head=self.modify()
        with self.assertRaisesRegex(ValueError,"full hexadecimal"):preview(self.repo,self.root,"test","HEAD",head)
        with self.assertRaisesRegex(ValueError,"not an ancestor"):preview(self.repo,self.root,"test",head,self.base)
    def test_no_baseline_scope_broad(self):
        head=self.modify();r=preview(self.repo,self.root,"other",self.base,head)
        self.assertEqual(r["selection_mode"],"broad-review");self.assertFalse(r["candidate_case_ids"])
    def test_actual_lab(self):
        script=Path(__file__).resolve().parents[1]/"examples/git_regression_lab.py"
        r=subprocess.run([sys.executable,"-B",str(script),"--output-dir",str(self.output/"lab")],capture_output=True,encoding="utf-8",timeout=100)
        self.assertEqual(r.returncode,0,r.stderr)
        result=json.loads(r.stdout)
        self.assertEqual(result["actual_retest_counts"]["passed"],2)
        self.assertIn("new-config.json",result["broad_preview"]["unmapped_paths"])
