"""Exercise the optional diagnostics on disposable files; import no source fixture."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from diagnostics import stamp_result


CLI = Path(__file__).with_name("diagnostics.py")


class Diagnostics(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in ("before", "after"):
            (self.root / name).mkdir()

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return target

    def snapshot(self):
        return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def run_cli(self, *args):
        before = self.snapshot()
        result = subprocess.run(
            [sys.executable, "-B", str(CLI), *map(str, args)], cwd=self.root,
            capture_output=True, text=True, check=False, timeout=15,
        )
        self.assertEqual(before, self.snapshot())
        return result

    def test_nested_candidates_exclusions_and_distinct_move_delete_endpoints(self):
        self.write("before/src/__ai__.md", "# Parent\n")
        self.write("before/src/old/__ai__.md", "# Old owner\n")
        self.write("after/src/__ai__.md", "# Parent\n")
        self.write("after/src/new/__ai__.md", "# New owner\n")
        result = self.run_cli(
            "candidates", "before", "after", "--root", "src", "--exclude", "src/generated",
            "--change", "R", "src/old/a.py", "src/new/a.py",
            "--change", "D", "src/old/deleted.py",
            "--change", "M", "src/common.py", "--change", "A", "src/generated/x.py",
            "--change", "A", "src-old/new.py",
        )
        self.assertEqual(0, result.returncode, result.stderr)
        for expected in (
            "Candidates only", "before src/old/a.py: candidate src/old/__ai__.md",
            "after src/new/a.py: candidate src/new/__ai__.md",
            "before src/old/deleted.py: candidate src/old/__ai__.md",
            "before src/common.py: candidate src/__ai__.md", "after src/common.py: candidate src/__ai__.md",
            "after src/generated/x.py: outside selected scope", "after src-old/new.py: outside selected scope",
        ):
            self.assertIn(expected, result.stdout)
        self.assertNotIn("after src/old/deleted.py", result.stdout)

    def test_absent_candidate_and_invalid_traversal_are_not_silent_success(self):
        result = self.run_cli("candidates", "before", "after", "--root", "src", "--change", "A", "src/no.py")
        self.assertEqual(0, result.returncode)
        self.assertIn("no candidate", result.stdout)
        bad = self.run_cli("candidates", "before", "after", "--root", "src", "--change", "D", "../escape.py")
        self.assertNotEqual(0, bad.returncode)
        self.assertIn("snapshot-relative", bad.stderr)

    def test_unchanged_review_is_not_labeled_stale_or_a_stamp_edit(self):
        text = "# Contract\n### Last Verified (CI)\nYesterday\n"
        for side in ("before", "after"):
            self.write(side + "/__ai__.md", text)
        r = self.run_cli("stamp", "before/__ai__.md", "after/__ai__.md")
        self.assertEqual(0, r.returncode)
        self.assertIn("unchanged; a reviewed contract need not be edited", r.stdout)

    def test_stamp_warning_does_not_hide_a_changed_rule(self):
        before = "# Contract\n### Last Verified (CI)\nYesterday\n### Allowed Dependencies\nNo outer imports\n"
        self.write("before/__ai__.md", before)
        after = before.replace("Yesterday", "Today")
        self.write("after/__ai__.md", after)
        r = self.run_cli("stamp", "before/__ai__.md", "after/__ai__.md")
        self.assertEqual(0, r.returncode)
        self.assertIn("stamp-only change; not evidence", r.stdout)
        self.assertIn("content or structure differs", stamp_result(before, after.replace("No outer", "Some outer")))
        self.assertIn("content or structure differs", stamp_result(before, after.replace("### Last", "## Last")))
        fenced = "# Contract\n````md\n### Last Verified (CI)\nYesterday\n````\n"
        self.assertIn("content or structure differs", stamp_result(fenced, fenced.replace("Yesterday", "Today")))

    def test_absolute_and_relative_outward_imports_and_from_alias(self):
        self.write("after/app/domain/__init__.py", "from .. import adapters\n")
        self.write("after/app/domain/rules.py", "import app.adapters.database\nfrom ..adapters import records\n")
        result = self.run_cli("imports", "after", "--inner", "app.domain", "--forbid", "app.adapters")
        self.assertEqual(1, result.returncode)
        self.assertIn("Inspected 2 Python files", result.stdout)
        for path, line in (("app/domain/__init__.py", 1), ("app/domain/rules.py", 1), ("app/domain/rules.py", 2)):
            self.assertIn(f"{path}:{line}: configured outward import app.adapters", result.stdout)

    def test_allowed_imports_and_nonselected_sources_are_not_executed(self):
        self.write("after/app/domain/rules.py", "from . import values\nimport app.adapters_extra\nraise RuntimeError('never import this')\n")
        self.write("after/app/domain_extra/rules.py", "import app.adapters\n")
        self.write("after/app/adapters/database.py", "this is broken Python();\n")
        result = self.run_cli("imports", "after", "--inner", "app.domain", "--forbid", "app.adapters")
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("Inspected 1 Python files", result.stdout)
        self.assertNotIn("configured outward import", result.stdout)

    def test_zero_inspected_bad_syntax_and_invalid_relative_import_are_distinct(self):
        no_files = self.run_cli("imports", "after", "--inner", "app.domain", "--forbid", "app.adapters")
        self.assertEqual(1, no_files.returncode)
        self.assertIn("No files inspected", no_files.stdout)
        for invalid in ("def :\n", "from ....adapters import x\n"):
            self.write("after/app/domain/rules.py", invalid)
            bad = self.run_cli("imports", "after", "--inner", "app.domain", "--forbid", "app.adapters")
            self.assertEqual(2, bad.returncode)
            self.assertIn("diagnostic:", bad.stderr)
            self.assertNotIn("Traceback", bad.stderr)


if __name__ == "__main__":
    unittest.main()
