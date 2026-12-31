import json
import tempfile
import unittest
from pathlib import Path
from skill_guides import ROOT, render
from install import plan

class SkillGuideTests(unittest.TestCase):
    def test_all_guides_are_current_and_packaged(self):
        generated = render()
        catalog = json.loads((ROOT / "skill-definition.json").read_text())["skills"]
        self.assertEqual(len(generated), len(catalog) + 1)
        owned = {row["path"] for row in json.loads((ROOT / "distribution.json").read_text())["files"]}
        for relative, content in generated.items():
            self.assertEqual((ROOT / relative).read_text(encoding="utf-8"), content)
            self.assertIn(relative.as_posix(), owned)
        self.assertIn("ACKNOWLEDGEMENTS.md", owned)

    def test_install_preview_contains_human_guides_and_credits(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory).resolve()
            mapping, conflicts = plan(ROOT, workspace, ["codex"])
            self.assertFalse(conflicts)
            for doc in render():
                self.assertIn(workspace / ".qa-agent" / doc, mapping)
                if doc.parts[0] == "skills":
                    self.assertIn(workspace / ".agents" / doc, mapping)
            self.assertIn(workspace / ".qa-agent/ACKNOWLEDGEMENTS.md", mapping)
            self.assertFalse((workspace / ".qa-agent").exists())
