"""Smoke-test manual setup in disposable projects, without provider calls."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.validate import ROOT, validate


class TemplateTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)

    def copy_team_files(self):
        for name in (".agents", "docs", "prompts"):
            for src in (ROOT / name).rglob("*"):
                dst = self.project / src.relative_to(ROOT)
                if src.is_file() and not dst.exists():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(src, dst)
        notice = self.project / ".agents/T3-Template-LICENSE"
        if not notice.exists():
            shutil.copyfile(ROOT / "LICENSE", notice)
        for name in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
            src, dst = ROOT / name, self.project / name
            original = dst.read_text(encoding="utf-8") if dst.exists() else ""
            rules = src.read_text(encoding="utf-8")
            if rules not in original:
                dst.write_text(original + rules, encoding="utf-8")

    def test_empty_folder(self):
        self.copy_team_files()
        context = self.project / "docs/PROJECT_CONTEXT.md"
        context.write_text(context.read_text(encoding="utf-8").replace(
            "- Name:", "- Name: Stockroom"), encoding="utf-8")
        (self.project / "README.md").write_text("# Stockroom\n", encoding="utf-8")
        self.assertEqual(validate(self.project), [])
        self.assertFalse((self.project / "global").exists())

    def test_existing_application(self):
        files = {"README.md": "# Orders\n", "AGENTS.md": "Keep CSV column order.\n",
                 "LICENSE": "Application license\n", "docs/DECISIONS.md": "Keep CSV export.\n",
                 "orders.py": "import csv, sys\ncsv.writer(sys.stdout).writerow(['Lee, Ana', 2])\n"}
        (self.project / "docs").mkdir()
        for path, content in files.items():
            (self.project / path).write_text(content, encoding="utf-8")
        self.copy_team_files()
        self.assertEqual(validate(self.project), [])
        self.copy_team_files()
        self.assertEqual((self.project / ".agents/T3-Template-LICENSE").read_bytes(),
                         (ROOT / "LICENSE").read_bytes())
        for name in ("README.md", "orders.py", "LICENSE", "docs/DECISIONS.md"):
            self.assertEqual((self.project / name).read_text(encoding="utf-8"), files[name])
        self.assertEqual((self.project / "AGENTS.md").read_text(encoding="utf-8"),
                         files["AGENTS.md"] + (ROOT / "AGENTS.md").read_text(encoding="utf-8"))
        output = subprocess.check_output([sys.executable, "orders.py"], cwd=self.project)
        self.assertEqual(output.strip(), b'"Lee, Ana",2')

    def test_damaged_template(self):
        self.copy_team_files()
        (self.project / ".agents/team/tester.md").unlink()
        (self.project / ".agents/skills/parallel-investigation/SKILL.md").write_text(
            "---\nname: [\n---\n", encoding="utf-8")
        (self.project / "README.md").write_text(
            "[Missing](missing.md)\ndocs/absent.md\n/home/example/private", encoding="utf-8")
        errors = "\n".join(validate(self.project))
        for expected in ("tester.md", "invalid skill metadata", "broken link",
                         "missing reference", "personal path"):
            self.assertIn(expected, errors)
