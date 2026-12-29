import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from doctor import inspect

class DoctorTests(unittest.TestCase):
    def test_read_only_missing_browser_and_skill_discovery(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as w:
            root,workspace=Path(d),Path(w)
            (root/'skill-definition.json').write_text(json.dumps({'package_version':'fixture','skills':[{'id':'qa-architect'}]}))
            with patch('doctor.version',return_value={'status':'missing'}):
                result=inspect(root,workspace,'codex')
            self.assertEqual(result['recorder']['status'],'build-required')
            self.assertEqual(result['workspace']['installed_skill_files'],0)
            self.assertEqual(result['workspace']['native_client_discovery'],'not-checked')
            self.assertEqual(list(workspace.iterdir()),[])
