import copy
import tempfile
import unittest
from pathlib import Path
from workflow_checks import check_handoff

class WorkflowChecks(unittest.TestCase):
    def record(self):
        return {'schema_version':'1.0','application_id':'fixture','environment':'local','revision':'abc','work_id':'WORK-1','stage_id':'run-1','role':'qa-test-execution','objective':'Run one selected local test','updated_at':'2026-12-29T00:00:00Z','status':'complete','activity':'execute','effect_scope':'local-fixture','inputs':[],'outputs':[{'path':'evidence.txt','provenance':'synthetic'}],'blockers':[]}

    def test_observed_output_required_for_execution(self):
        r=self.record();self.assertEqual(check_handoff(r),[])
        for value in ('user-reported','assumed','missing'):
            copy_r=copy.deepcopy(r);copy_r['outputs'][0]['provenance']=value
            self.assertTrue(check_handoff(copy_r))
        r['blockers']=['missing result'];self.assertTrue(check_handoff(r))

    def test_external_effect_requires_scoped_receipt(self):
        r=self.record();r['effect_scope']='approved-external-effect'
        self.assertTrue(check_handoff(r));r['authorization_reference']='fixture:human-request'
        self.assertEqual(check_handoff(r),[])
        r.update(activity='publish',effect_scope='local-read-only')
        self.assertTrue(check_handoff(r))

    def test_blocked_requires_reason_and_no_claimed_completion(self):
        r=self.record();r.update(status='blocked',outputs=[],blockers=['Tool unavailable'])
        self.assertEqual(check_handoff(r),[])
        r['blockers']=[];self.assertTrue(check_handoff(r))

    def test_paths_are_relative_nonempty_and_contained(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);r=self.record()
            self.assertTrue(check_handoff(r,root))
            (root/'evidence.txt').write_text('local synthetic run receipt')
            self.assertEqual(check_handoff(r,root),[])
            r['outputs'][0]['path']='../evidence.txt';self.assertTrue(check_handoff(r,root))
