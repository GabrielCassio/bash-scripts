import tempfile
import unittest
from pathlib import Path

from scripts.run_container_script import resolve_script


class ResolveScriptTests(unittest.TestCase):
    def test_accepts_a_script_inside_the_selected_workspace(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            scripts = Path(temporary_directory) / "scripts"
            scripts.mkdir()
            script = scripts / "nested.sh"
            script.write_text("exit 7\n", encoding="utf-8")

            self.assertEqual(resolve_script(scripts, ".sh", "nested.sh"), script.resolve())

    def test_rejects_absolute_paths_traversal_wrong_extensions_and_missing_files(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            scripts = Path(temporary_directory) / "scripts"
            scripts.mkdir()
            for value in ("/tmp/example.sh", "../example.sh", "not-a-script.txt", "missing.sh"):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    resolve_script(scripts, ".sh", value)

    def test_rejects_symlinks_that_escape_the_workspace(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            scripts = root / "scripts"
            scripts.mkdir()
            external_script = root / "outside.sh"
            external_script.write_text("exit 0\n", encoding="utf-8")
            link = scripts / "outside.sh"
            try:
                link.symlink_to(external_script)
            except (NotImplementedError, OSError):
                self.skipTest("symlinks are unavailable on this platform")

            with self.assertRaises(ValueError):
                resolve_script(scripts, ".sh", link.name)


if __name__ == "__main__":
    unittest.main()
