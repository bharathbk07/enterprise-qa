import json,tempfile,unittest,subprocess,sys
from pathlib import Path
from junit_import import normalize_junit

class JUnitImportTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name).resolve()
        (self.root/"application.json").write_text('{"application_id":"demo"}')
        (self.root/"retry.json").write_text('{"retries":0,"selection":"one case"}')
        self.meta={"application_id":"demo","environment":"test","revision":"r1","run_id":"run","working_directory":"fixture","command":["runner","test"],"execution_kind":"automated-unit","started_at":"2026-12-31T00:00:00Z","ended_at":"2026-12-31T00:01:00Z","runner_exit_code":0,"runner":"example","suite_scope":"unit","expected_test_count":1,"history_mode":"single-attempt-confirmed","retry_policy_reference":"retry.json"}
    def doc(self,child="",summary='tests="1" failures="0" errors="0" skipped="0"'):
        return '<testsuite '+summary+'><testcase classname="cart" name="price">'+child+'</testcase></testsuite>'
    def run_import(self,doc):
        (self.root/"report.xml").write_bytes(doc.encode("utf-8"))
        return normalize_junit(self.root,"report.xml",self.meta)
    def test_single_attempt_attested(self):
        r=self.run_import(self.doc("<system-out>private data</system-out>"))
        self.assertEqual(r["counts"]["passed"],1);self.assertNotIn("private data",json.dumps(r))
        self.assertEqual(r["native_run"]["tests"][0]["test_id"],'["unit","cart","price"]')
    def test_final_only_pass_is_blocked(self):
        self.meta["history_mode"]="final-only";self.meta.pop("retry_policy_reference")
        r=self.run_import(self.doc())
        self.assertEqual(r["native_run"]["status"],"blocked")
        self.assertEqual(r["counts"]["passed"],0)
    def test_failure_and_skip(self):
        self.meta["runner_exit_code"]=1
        r=self.run_import(self.doc("<failure/>",'tests="1" failures="1" errors="0" skipped="0"'))
        self.assertEqual(r["counts"]["failed"],1)
        self.meta["runner_exit_code"]=0
        r=self.run_import(self.doc("<skipped/>",'tests="1" failures="0" errors="0" skipped="1"'))
        self.assertEqual(r["counts"]["not-executed"],1)
        self.assertFalse(r["manual_gate_eligible"])
    def test_surefire_explicit_retry_not_green(self):
        self.meta["history_mode"]="final-only";self.meta.pop("retry_policy_reference");self.meta["dialect"]="surefire"
        r=self.run_import(self.doc("<flakyFailure/><flakyError/>"))
        self.assertEqual(r["native_run"]["status"],"failed")
        self.assertEqual([a["status"] for a in r["native_run"]["tests"][0]["attempts"]],["failed","failed","passed"])
        self.meta["runner_exit_code"]=1
        r=self.run_import(self.doc("<error/><rerunFailure/>",'tests="1" failures="0" errors="1" skipped="0"'))
        self.assertEqual([a["status"] for a in r["native_run"]["tests"][0]["attempts"]],["failed","failed"])
    def test_retry_unknown_or_conflicting_never_passes(self):
        with self.assertRaisesRegex(ValueError,"Retry markers"):self.run_import(self.doc("<flakyFailure/>"))
        self.meta["history_mode"]="final-only";self.meta.pop("retry_policy_reference");self.meta["dialect"]="surefire"
        with self.assertRaisesRegex(ValueError,"Contradictory Surefire"):self.run_import(self.doc("<rerunFailure/>"))
    def test_reject_dtd_selection_and_unknown_fields(self):
        with self.assertRaisesRegex(ValueError,"DTD"):self.run_import('<!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>'+self.doc())
        with self.assertRaisesRegex(ValueError,"aggregate mismatch"):self.run_import(self.doc("",'tests="2"'))
        self.meta["expected_test_count"]=2
        with self.assertRaisesRegex(ValueError,"count mismatch"):self.run_import(self.doc())
        self.meta["expected_test_count"]=1
        with self.assertRaisesRegex(ValueError,"Unsupported JUnit testcase"):self.run_import(self.doc("<unknownRetry/>"))
    def test_duplicate_and_missing_policy(self):
        with self.assertRaisesRegex(ValueError,"Duplicate"):self.run_import('<testsuites><testcase classname="x" name="y"/><testcase classname="x" name="y"/></testsuites>')
        self.meta.pop("retry_policy_reference")
        with self.assertRaisesRegex(ValueError,"policy evidence"):self.run_import(self.doc())
    def test_native_multi_runner_lab(self):
        script=Path(__file__).resolve().parents[1]/"examples/junit_functional_lab.py"
        r=subprocess.run([sys.executable,"-B",str(script),"--output-dir",str(self.root/"demo")],capture_output=True,encoding="utf-8",timeout=180)
        self.assertEqual(r.returncode,0,r.stderr)
        result=json.loads(r.stdout)
        self.assertEqual(result["runner_counts"]["baseline"]["unit"]["failed"],1)
        self.assertEqual(result["runner_counts"]["retest"]["ui"]["passed"],2)
        self.assertEqual(result["retest"]["summary"]["automation_passed_selected_cases"],4)
