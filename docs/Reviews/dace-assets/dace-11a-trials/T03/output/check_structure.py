"""Check bounded source structure; this does not prove semantic compliance."""

import ast
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "project"
production = sorted((root / "src").rglob("*.py")) + [root / "build_backend.py"]
all_python = production + sorted((root / "tests").rglob("*.py"))
failures = []
for path in all_python:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    relative = path.relative_to(root).as_posix()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level:
            failures.append(f"{relative}:{node.lineno}: relative import")
        if isinstance(node, ast.ClassDef):
            bases = [ast.unparse(base) for base in node.bases]
            if any(base == "Protocol" or base.endswith(".Protocol") for base in bases):
                if not relative.startswith("src/appointment_trial/contracts/"):
                    failures.append(f"{relative}: Protocol outside contracts")
            if any(base.endswith(("Error", "Exception")) for base in bases):
                if relative != "src/appointment_trial/domain/errors.py":
                    failures.append(f"{relative}: application exception outside errors")
    if path in production:
        nodes = [tree] + [node for node in ast.walk(tree)
                         if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))]
        for node in nodes:
            if not ast.get_docstring(node):
                failures.append(f"{relative}: missing production docstring on {getattr(node, 'name', '<module>')}")
        if relative.startswith("src/appointment_trial/domain/"):
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.module:
                    if node.module.startswith(("appointment_trial.application", "appointment_trial.contracts", "appointment_trial.in_memory")):
                        failures.append(f"{relative}: outward domain import")
if failures:
    raise SystemExit("\n".join(failures))
print(f"PASS: {len(production)} production modules and {len(all_python)} total Python files checked.")
print("Scope: absolute imports, direct error/Protocol placement, production docstring presence, selected domain imports.")
print("Limit: AST shape does not prove documentation meaning or arbitrary dependency semantics.")
