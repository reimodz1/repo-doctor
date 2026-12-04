import tempfile
import unittest
from pathlib import Path
from repo_doctor import scan

class DiagnosticsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def codes(self):
        return {item["code"] for item in scan(self.root)}

    def test_missing_documentation(self):
        self.assertIn("no-readme", self.codes())
        self.assertIn("no-gitignore", self.codes())

    def test_invalid_json(self):
        (self.root / "package.json").write_text("{", encoding="utf-8")
        self.assertIn("invalid-config", self.codes())

    def test_invalid_toml(self):
        (self.root / "pyproject.toml").write_text("[", encoding="utf-8")
        self.assertIn("invalid-config", self.codes())

    def test_invalid_dependencies(self):
        (self.root / "package.json").write_text('{"dependencies": []}', encoding="utf-8")
        self.assertIn("invalid-field", self.codes())

    def test_clean_project(self):
        for name, content in {"README.md": "# Example", ".gitignore": "node_modules/", "package.json": "{}", "package-lock.json": "{}"}.items():
            (self.root / name).write_text(content, encoding="utf-8")
        self.assertEqual(scan(self.root), [])

if __name__ == "__main__":
    unittest.main()
