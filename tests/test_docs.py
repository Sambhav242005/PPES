import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_docs import check


class DocumentationTests(unittest.TestCase):
    def test_links_and_fences(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "[ok](guide.md)\n[case](Guide.md)\n[escape](../elsewhere.md)\n"
                "```md\n[example](ignored.md)\n```\n~~~text\nunclosed\n",
                encoding="utf-8",
            )
            (root / "guide.md").write_text("# Guide\n", encoding="utf-8")
            errors = check(root, {"README.md", "guide.md"})
            self.assertEqual(len(errors), 3)
            self.assertIn("Guide.md", errors[0])
            self.assertIn("leaves repository", errors[1])
            self.assertIn("unclosed code fence", errors[2])
