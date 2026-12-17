import tempfile
import unittest
from pathlib import Path

from src.wf_lint import lint_n8n_json, lint_workspace


class TestWorkflowHub(unittest.TestCase):
    def test_all_shipped_workflows_pass_lint(self) -> None:
        root = Path(__file__).resolve().parent.parent
        results = lint_workspace(root)
        self.assertEqual(len(results), 5)
        for res in results:
            self.assertTrue(res.passed, msg=f"{res.file_path} failed: {res.errors}")

    def test_linter_catches_hardcoded_secret(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad = Path(tmpdir) / "bad.json"
            bad.write_text('{"name": "jw_bad", "nodes": [{"id": "1"}], "connections": {}, "token": "sk-1234567890abcdef1234"}', encoding="utf-8")
            res = lint_n8n_json(bad)
            self.assertFalse(res.passed)
            self.assertIn("potential hardcoded secret detected", res.errors)


if __name__ == "__main__":
    unittest.main()
