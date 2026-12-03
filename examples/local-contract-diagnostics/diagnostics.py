"""Read-only illustrations for changed-path candidates and static Python imports."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path, PurePosixPath
import re


def relative(value: str) -> PurePosixPath:
    """Accept portable snapshot-relative paths, not drives or traversals."""
    path = PurePosixPath(value)
    if not path.parts or path.is_absolute() or ".." in path.parts or ":" in value or "\\" in value:
        raise ValueError(f"expected a snapshot-relative POSIX path: {value!r}")
    return path


def inside(path: PurePosixPath, roots: tuple[PurePosixPath, ...]) -> bool:
    """Match a directory prefix by components, not string prefix."""
    return any(path.is_relative_to(root) for root in roots)


def regular_file(root: Path, path: PurePosixPath) -> Path | None:
    """Find a regular file without following symlinks below the chosen root."""
    current = root
    for component in path.parts:
        current = current / component
        if current.is_symlink():
            return None
    return current if current.is_file() else None


def candidate(root: Path, path: PurePosixPath) -> PurePosixPath | None:
    """Find a nearest on-disk candidate; do not infer authority or coverage."""
    for parent in path.parents:
        contract = parent / "__ai__.md"
        if regular_file(root, contract):
            return contract
    return None


def changed_owners(before: Path, after: Path, roots, excluded, changes) -> list[str]:
    """Report separate before/after candidates for explicit change rows."""
    lines = []
    for kind, *names in changes:
        if kind not in {"A", "M", "D", "R"} or len(names) != (2 if kind == "R" else 1):
            raise ValueError("changes must be A/M/D PATH or R OLD NEW")
        paths = [relative(name) for name in names]
        endpoints = []
        if kind in {"M", "D", "R"}:
            endpoints.append(("before", before, paths[0]))
        if kind in {"A", "M", "R"}:
            endpoints.append(("after", after, paths[-1]))
        for label, root, path in endpoints:
            if not inside(path, roots) or inside(path, excluded):
                lines.append(f"{label} {path}: outside selected scope")
                continue
            owner = candidate(root, path)
            lines.append(f"{label} {path}: candidate {owner}" if owner else f"{label} {path}: no candidate")
    return lines


HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
STAMP_TITLE = "Last Verified (CI)"


def without_stamp(text: str) -> tuple[str, int]:
    """Remove only the example's named ATX stamp section outside fenced code."""
    content, fence, omitted_level, stamps = [], None, None, 0
    for line in text.splitlines():
        marker = FENCE.fullmatch(line)
        if marker and fence is None:
            fence = marker[1]
        elif marker and fence and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
            fence = None
        elif fence is None:
            heading = HEADING.fullmatch(line)
            if heading:
                level = len(heading[1])
                if omitted_level is not None and level <= omitted_level:
                    omitted_level = None
                if heading[2] == STAMP_TITLE:
                    content.append(line)
                    omitted_level = level
                    stamps += 1
        if omitted_level is None:
            content.append(line)
    return "\n".join(content), stamps


def stamp_result(before: str, after: str) -> str:
    """Distinguish unchanged content from an optional stamp-only warning."""
    if before == after:
        return "unchanged; a reviewed contract need not be edited"
    old, old_count = without_stamp(before)
    new, new_count = without_stamp(after)
    if old_count == new_count == 1 and old == new:
        return "warning: stamp-only change; not evidence that a check ran"
    return "content or structure differs; inspect the actual contract and checked state"


def matches(name: str, prefix: str) -> bool:
    """Match a complete dotted module segment."""
    return name == prefix or name.startswith(prefix + ".")


def imports(tree: ast.AST, package: tuple[str, ...]):
    """Yield absolute names and resolve relative imports within the chosen source root."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for item in node.names:
                yield node.lineno, item.name
        elif isinstance(node, ast.ImportFrom):
            if node.level > len(package):
                raise ValueError(f"line {node.lineno}: relative import leaves source package")
            base = package[:len(package) - node.level + 1] if node.level else ()
            module = ".".join((*base, node.module or "")).rstrip(".")
            if node.module is None and not module:
                raise ValueError(f"line {node.lineno}: missing source package")
            yield node.lineno, module
            for item in node.names:
                if item.name != "*":
                    yield node.lineno, module + "." + item.name


def import_report(root: Path, inner: str, forbidden: tuple[str, ...]) -> tuple[int, tuple[str, ...]]:
    """Parse selected files without importing them or evaluating code."""
    findings, inspected = set(), 0
    for path in sorted(root.rglob("*.py")):
        name = PurePosixPath(path.relative_to(root).as_posix())
        parts = name.with_suffix("").parts
        if not matches(".".join(parts), inner) or not regular_file(root, name):
            continue
        tree = ast.parse(path.read_bytes(), filename=name.as_posix())
        inspected += 1
        for line, module in imports(tree, parts[:-1]):
            if any(matches(module, prefix) for prefix in forbidden):
                findings.add(f"{name}:{line}: configured outward import {module}")
    return inspected, tuple(sorted(findings))


def main(argv=None) -> int:
    """Print diagnostics to stdout; never modify the selected snapshots."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    changed = commands.add_parser("candidates")
    changed.add_argument("before", type=Path)
    changed.add_argument("after", type=Path)
    changed.add_argument("--root", type=relative, action="append", required=True)
    changed.add_argument("--exclude", type=relative, action="append", default=[])
    changed.add_argument("--change", nargs="+", action="append", required=True)
    stamp = commands.add_parser("stamp")
    stamp.add_argument("before", type=Path)
    stamp.add_argument("after", type=Path)
    scan = commands.add_parser("imports")
    scan.add_argument("source_root", type=Path)
    scan.add_argument("--inner", required=True)
    scan.add_argument("--forbid", action="append", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "candidates":
            if not args.before.is_dir() or not args.after.is_dir():
                raise ValueError("choose two existing snapshot directories")
            print("Candidates only: interpret declared scope, exclusions and governing authority.")
            for line in changed_owners(args.before, args.after, args.root, args.exclude, args.change):
                print(line)
        elif args.command == "stamp":
            print(stamp_result(args.before.read_text(encoding="utf-8"), args.after.read_text(encoding="utf-8")))
        else:
            if not args.source_root.is_dir() or any(
                not all(part.isidentifier() for part in value.split("."))
                for value in (args.inner, *args.forbid)
            ):
                raise ValueError("choose an existing source root and dotted module prefixes")
            inspected, findings = import_report(args.source_root, args.inner, tuple(args.forbid))
            print(f"Inspected {inspected} Python files (static configured prefixes only).")
            for finding in findings:
                print(finding)
            if not inspected:
                print("No files inspected; no boundary evidence.")
            return int(bool(findings) or not inspected)
    except (OSError, ValueError, SyntaxError) as error:
        parser.exit(2, f"diagnostic: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
