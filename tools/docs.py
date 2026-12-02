"""Documentation checks and catalog materialization; never executes document commands."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from doclib import catalog_text, validate
from source_ledger import validate_sources


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "catalog", "sources"))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="check generated catalog without writing")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.command == "sources":
        counts, errors = validate_sources(root)
        print("Source dispositions: " + ", ".join(f"{key}={value}" for key, value in sorted(counts.items())))
    else:
        docs, errors = validate(root, check_catalog=args.command == "check" or args.check,
                                allow_catalog_output=args.command == "catalog" and not args.check)
        if args.command == "catalog" and not args.check and not errors:
            (root / "catalog.json").write_text(catalog_text(docs, root), encoding="utf-8")
            print("Wrote catalog.json")
        print(f"Checked {len(docs)} Markdown artifacts")
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("PASS (structural evidence; semantic review and approval remain separate)")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
