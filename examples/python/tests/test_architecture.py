"""Bounded fixture checks support, rather than replace, semantic source review."""

import ast
from pathlib import Path
import subprocess
import sys
import unittest

from guide_fixture.domain import Request, RequestNote, RequestStatus

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "src/guide_fixture"


class Architecture(unittest.TestCase):
    def test_production_and_tests_use_absolute_imports(self):
        paths = list(PACKAGE.rglob("*.py")) + list((ROOT / "tests").glob("*.py")) + [ROOT / "migration_demo.py"]
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                tree = ast.parse(path.read_text(encoding="utf-8"))
                self.assertFalse(any(isinstance(n, ast.ImportFrom) and n.level for n in ast.walk(tree)))

    def test_known_native_concepts_and_failures_have_domain_owners(self):
        for concept in (Request, RequestNote, RequestStatus):
            self.assertTrue(concept.__module__.startswith("guide_fixture.domain."))
        for path in PACKAGE.rglob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            if path.is_relative_to(PACKAGE / "domain"):
                imports = [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
                self.assertTrue(all(not name.startswith(("sqlalchemy", "pydantic", "guide_fixture.application",
                                                        "guide_fixture.repositories", "guide_fixture.contracts")) for name in imports))
            for node in ast.walk(tree):
                if not isinstance(node, ast.ClassDef):
                    continue
                bases = [ast.unparse(base) for base in node.bases]
                if any(base.endswith(("Exception", "Error")) for base in bases):
                    self.assertEqual(PACKAGE / "domain/errors.py", path)
                if "Protocol" in bases:
                    self.assertTrue(path.is_relative_to(PACKAGE / "contracts"))

    def test_production_docstring_coverage_and_boundary_sections(self):
        for path in [*PACKAGE.rglob("*.py"), ROOT / "migration_demo.py"]:
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in [tree, *(n for n in ast.walk(tree) if isinstance(n, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)))]:
                with self.subTest(path=path.name, element=getattr(node, "name", "module")):
                    self.assertTrue(ast.get_docstring(node), "explicit production elements need meaningful documentation")
            if path.parent.name == "contracts":
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        text = ast.get_docstring(node)
                        self.assertIn("Args:", text)
                        self.assertIn("Returns:", text)
                        self.assertIn("Raises:", text)
        self.assertIn("Attributes:", Request.__doc__)
        self.assertIn("Attributes:", RequestNote.__doc__)

    def test_imports_do_not_open_an_engine_or_session(self):
        code = '''from unittest.mock import patch
with patch("sqlalchemy.create_engine", side_effect=AssertionError("engine opened at import")), patch("sqlalchemy.orm.Session.__init__", side_effect=AssertionError("Session opened at import")):
    import guide_fixture
    import guide_fixture.application
    import guide_fixture.repositories
    import guide_fixture.transactions
    from guide_fixture.orm import Base
    assert set(Base.metadata.tables) == {"request", "request_note"}
print("PASS: import declares native types/contracts/metadata without resource creation")
'''
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
