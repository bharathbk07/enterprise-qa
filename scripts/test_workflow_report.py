import tempfile,unittest
from pathlib import Path
from agent_workflow import new_state
from workflow_report import render

class WorkflowReportTests(unittest.TestCase):
    def test_report_escapes_hostile_labels_and_does_not_claim_unexecuted_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            state=new_state({'application_id':'fixture','environment':'test','revision':'rev','work_id':'WORK-1','scope':'offline-artifact','intent':'repository-review','objective':'<script>alert(1)</script>'})
            result=render(state,Path(directory))
            self.assertIn('&lt;script&gt;alert(1)&lt;/script&gt;',result)
            self.assertNotIn('<script>',result)
            self.assertIn('No native test receipt available',result)
            self.assertIn('not requirements coverage or release readiness',result)
            self.assertIn('Selected workflow has open or failed stages',result)
