import tempfile
import unittest
from pathlib import Path

from scripts.validate_repository import find_broken_links, validate_structure


class ValidateRepositoryTests(unittest.TestCase):
    def test_reports_missing_sandbox_paths(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            errors = validate_structure(Path(temporary_directory))

            self.assertIn("missing required path: README.md", errors)
            self.assertIn("missing required path: compose.yaml", errors)

    def test_reports_obsolete_educational_templates(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            obsolete = root / ".github/ISSUE_TEMPLATE/exercise_request.yml"
            obsolete.parent.mkdir(parents=True)
            obsolete.touch()

            self.assertIn(
                "obsolete path must be removed: .github/ISSUE_TEMPLATE/exercise_request.yml",
                validate_structure(root),
            )

    def test_reports_missing_local_markdown_link(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "README.md").write_text("[Missing](missing.md)\n", encoding="utf-8")

            self.assertEqual(
                find_broken_links(root),
                ["README.md:1: broken local link: missing.md"],
            )

    def test_ignores_external_links_and_accepts_existing_targets(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "guide.md").write_text("Guide\n", encoding="utf-8")
            (root / "README.md").write_text(
                "[Guide](guide.md) [External](https://example.com)\n",
                encoding="utf-8",
            )

            self.assertEqual(find_broken_links(root), [])

    def test_rejects_links_that_escape_repository(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory) / "repository"
            root.mkdir()
            (root / "README.md").write_text("[Outside](../outside.md)\n", encoding="utf-8")

            self.assertEqual(
                find_broken_links(root),
                ["README.md:1: broken local link: ../outside.md"],
            )


if __name__ == "__main__":
    unittest.main()
