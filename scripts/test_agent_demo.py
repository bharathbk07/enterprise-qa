import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from agent_workflow import replay

class AgentDemoTests(unittest.TestCase):
    def test_real_fixture_fails_then_passes_separate_revision(self):
        source=Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)/'demo'
            p=subprocess.run([sys.executable,'-B',str(source/'examples/agent_workflow_smoke.py'),'--output-dir',str(root)],capture_output=True,text=True,timeout=30)
            self.assertEqual(p.returncode,0,p.stderr)
            summary=json.loads((root/'summary.json').read_text())
            self.assertEqual(summary['baseline']['failed'],1)
            self.assertEqual(summary['retest']['passed'],2)
            self.assertNotEqual(summary['baseline_revision'],summary['retest_revision'])
            for label,status in (('baseline','failed'),('retest','complete')):
                state=json.loads((root/label/'state.json').read_text())
                actual=next(s for s in replay(state,root)['stages'] if s['id']=='execute')
                self.assertEqual(actual['status'],status)
                self.assertIn('Native test outcomes',(root/label/'report.html').read_text())
