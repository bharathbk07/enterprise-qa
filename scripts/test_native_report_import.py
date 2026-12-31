import json, tempfile, unittest, subprocess, sys
from pathlib import Path
from native_report_import import import_playwright

class ReportImportTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.root=Path(self.temp.name).resolve()
        self.write("application.json",{"application_id":"lab"})
        self.metadata={"application_id":"lab","environment":"test","revision":"r1","run_id":"run-1","working_directory":"tests","command":["playwright","test"],"execution_kind":"automated-e2e","started_at":"2026-12-31T00:00:00Z","ended_at":"2026-12-31T00:01:00Z","runner_exit_code":0}
    def write(self,name,v):(self.root/name).write_text(json.dumps(v))
    def report(self,status="expected",attempts=("passed",),expected="passed"):
        return {"suites":[{"specs":[{"id":"stable-spec","title":"Checkout","tests":[{"projectName":"Chromium","projectId":"chromium","expectedStatus":expected,"status":status,"results":[{"status":s,"retry":i,"attachments":[{"path":"/outside/private"}],"stdout":[{"text":"private marker"}]} for i,s in enumerate(attempts)]}]}],"suites":[]}],"errors":[],"stats":{k:int(k==status) for k in ("expected","unexpected","flaky","skipped")}}
    def imported(self,report):self.write("report.json",report);return import_playwright(self.root,"report.json",self.metadata)
    def test_actual_attempts_and_id_no_raw_payload(self):
        result=self.imported(self.report())
        self.assertEqual(result["native_run"]["status"],"passed")
        self.assertEqual(result["native_run"]["tests"][0]["test_id"],'["chromium","stable-spec"]')
        self.assertNotIn("private marker",json.dumps(result));self.assertNotIn("/outside/private",json.dumps(result))
        self.assertFalse(result["manual_gate_eligible"])
    def test_flaky_retains_failure_even_exit_zero(self):
        r=self.imported(self.report("flaky",("failed","passed")))
        self.assertEqual(r["native_run"]["status"],"failed")
        self.assertEqual([a["status"] for a in r["native_run"]["tests"][0]["attempts"]],["failed","passed"])
    def test_expected_failure_not_green(self):
        r=self.imported(self.report("expected",("failed",),"failed"))
        self.assertEqual(r["native_run"]["status"],"failed")
    def test_skips_not_pass(self):
        r=self.imported(self.report("skipped",("skipped",),"skipped"))
        self.assertEqual(r["native_run"]["status"],"not-executed")
    def test_bad_statistics_duplicate_id_retry_and_status(self):
        r=self.report();r["stats"]["expected"]=2
        with self.assertRaisesRegex(ValueError,"statistics"):self.imported(r)
        r=self.report();r["suites"][0]["specs"]*=2
        with self.assertRaisesRegex(ValueError,"Duplicate"):self.imported(r)
        r=self.report();r["suites"][0]["specs"][0]["tests"][0]["results"][0]["retry"]=1
        with self.assertRaisesRegex(ValueError,"retry"):self.imported(r)
        with self.assertRaisesRegex(ValueError,"Unexpected"):self.imported(self.report("unexpected",("skipped",)))
    def test_reject_wrong_application_and_external_path(self):
        self.metadata["application_id"]="other"
        with self.assertRaisesRegex(ValueError,"mismatch"):self.imported(self.report())
        self.metadata["application_id"]="lab"
        with self.assertRaisesRegex(ValueError,"Unsafe"):import_playwright(self.root,"../report.json",self.metadata)
    def test_native_ui_api_lab(self):
        script=Path(__file__).resolve().parents[1]/"examples/native_functional_lab.py"
        result=subprocess.run([sys.executable,"-B",str(script),"--output-dir",str(self.root/"demo")],capture_output=True,encoding="utf-8",timeout=150)
        self.assertEqual(result.returncode,0,result.stderr)
        evidence=json.loads(result.stdout)
        self.assertEqual(evidence["test_counts"]["baseline"]["failed"],2)
        self.assertEqual(evidence["test_counts"]["retest"]["passed"],5)
        self.assertEqual(evidence["retest"]["summary"]["unresolved_acceptance"],1)
        for run in ("baseline","retest"):
            self.assertGreater((self.root/"demo/media"/("native-checkout-"+run+".png")).stat().st_size,1000)
