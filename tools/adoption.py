"""Read-only adoption checks and explicit, new-directory diagnostic exports.

No network, provider operations, source research, or embedded command execution.
Native formats are governed by Canon/Adoption and profiles/README.md.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile

from doclib import catalog_text, read_document, validate

OWNER = "docs/Authoritative/Identity/core-profile-obligations.md"
OWNER_ID = "craig-architecture-core-profile-obligations"
CATALOG_OWNER = "docs/Authoritative/Canon/Adoption/catalog-and-resolution.md"
PROFILE_POLICY = "docs/Authoritative/Identity/initial-profile-and-version-policy.md"
PROFILE_POLICY_ID = "craig-architecture-docs-authoritative-identity-initial-profile-and-version-policy"
SHA = re.compile(r"[0-9a-f]{40}")


class AdoptionError(ValueError):
    pass


def load_json(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise AdoptionError(f"duplicate JSON key: {key}")
            result[key] = value
        return result
    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    require(isinstance(value, dict), "native artifact must be a JSON object")
    return value


def safe_path(root, name):
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise AdoptionError(f"invalid local path: {name!r}")
    parts = PurePosixPath(name)
    if parts.is_absolute() or any(p in (".", "..") for p in name.split("/")):
        raise AdoptionError(f"path escapes or aliases snapshot: {name}")
    target = root.joinpath(*parts.parts)
    if not target.resolve().is_relative_to(root.resolve()):
        raise AdoptionError(f"path escapes snapshot: {name}")
    if any(p.is_symlink() for p in (target, *target.parents) if p != root.parent):
        raise AdoptionError(f"symlink in snapshot path: {name}")
    return target


def require(condition, message):
    if not condition:
        raise AdoptionError(message)


def check_profile(root):
    root = root.resolve()
    profile = load_json(root / "profiles/core.json")
    require(profile.get("artifact_schema") == "craig-architecture-profile-v1", "unsupported profile format")
    require(profile.get("id") == "core" and profile.get("lifecycle") in ("candidate", "active")
            and profile.get("collection_version") is None, "unsupported lifecycle or unassigned collection version")
    if profile["lifecycle"] == "active":
        require((root / PROFILE_POLICY).is_file(), "active profile lacks approved selection-policy owner")
        decision = read_document(root / PROFILE_POLICY)
        require(decision.meta.get("id") == PROFILE_POLICY_ID and decision.meta.get("doc_class") == "authoritative"
                and decision.meta.get("status") == "active", "active profile requires an active authoritative selection-policy owner")
    expected_owner = {"id": OWNER_ID, "path": OWNER}
    require(profile.get("owner") == expected_owner, "wrong profile requirement owner")
    owner = read_document(root / OWNER)
    require(owner.meta.get("id") == OWNER_ID and owner.meta.get("doc_class") == "authoritative"
            and owner.meta.get("status") == "active", "requirement owner must be active authoritative core")
    rows = re.findall(r"^\| ([^|]+?) \| ([^|]+?) \|$", owner.visible, re.M)[2:]
    section = owner.visible.split("### Conditional modeling obligations", 1)[1].split("### Additional profiles", 1)[0]
    conditions = re.findall(r"^- ([^:\n]+): (.+)$", section, re.M)
    require(len(rows) == 10 and len(conditions) == 7, "core source shape changed; assess profile semantics")
    expected = []
    for prefix, kind, statements, fragment in (
        ("U", "universal", rows, "minimum-obligations"),
        ("C", "conditional", conditions, "conditional-modeling-obligations"),
    ):
        for index, (name, text) in enumerate(statements, 1):
            expected.append(dict(id=f"{prefix}{index:02}", kind=kind, name=name,
                                 statement=text if prefix == "U" else name + ": " + text,
                                 owner=expected_owner | {"fragment": fragment}))
    require(profile.get("requirements") == expected, "profile statements/IDs/applicability/owners differ from exact core mapping")
    docs, errors = validate(root)
    require(not errors, "document/catalog closure failed: " + "; ".join(errors[:8]))
    active = {d.meta.get("id"): d for d in docs if not d.native and d.meta.get("doc_class") == "authoritative"
              and d.meta.get("status") == "active"}
    readings = profile.get("supporting_reading")
    require(isinstance(readings, list) and readings and all(isinstance(x, str) for x in readings)
            and len(readings) == len(set(readings)), "invalid supporting reading IDs")
    require(all(x in active for x in readings), "supporting reading must resolve locally to active authoritative content")
    require(load_json(root / "catalog.json").get("governing_document") == CATALOG_OWNER, "missing consumer catalog owner")
    return profile


def selected(name):
    """Explicit consumer surface; never an entire authoring checkout."""
    if name in ("README.md", "docs/README.md", "tools/README.md", "tools/requirements.txt"):
        return True
    if name in (OWNER, PROFILE_POLICY, "docs/Authoritative/Identity/initial-release-scope.md",
                "docs/Authoritative/Identity/approval-and-deviation-policy.md"):
        return True
    if name.startswith(("docs/Authoritative/Canon/", "templates/", "examples/", "profiles/")):
        return True
    return name.startswith("tools/") and name.count("/") == 1 and name.endswith(".py")


def fingerprint(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def inventory(root):
    result = {}
    for path in root.rglob("*"):
        require(not path.is_symlink(), "snapshot contains a symlink")
        # Python execution creates these untracked outputs; they are not snapshot content.
        if any(part in ("__pycache__", ".venv") for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path != root / "snapshot-manifest.json":
            result[path.relative_to(root).as_posix()] = fingerprint(path)
    return result


def check_binding(project, profile, revision):
    binding = load_json(project / "binding.example.json")
    require(binding.get("artifact_schema") == "craig-architecture-binding-example-v1"
            and binding.get("is_example") is True, "not an example binding")
    require(binding.get("source_commit") == revision and SHA.fullmatch(revision or ""), "binding does not match immutable snapshot")
    require(binding.get("collection_version") is None and binding.get("profile") == "core"
            and binding.get("profile_lifecycle") == profile["lifecycle"] and binding.get("conformance") == "not_claimed",
            "unreleased example binding cannot claim conformance or a different profile lifecycle")
    require(binding.get("scope") == ["src/", "tests/", "README.md", "__ai__.md", "binding.example.json", "spec/"], "example scope changed")
    records = binding.get("obligations")
    require(isinstance(records, list) and all(isinstance(x, dict) for x in records)
            and [x.get("id") for x in records] == [x["id"] for x in profile["requirements"]], "binding must account for all seventeen obligations exactly once")
    for record, requirement in zip(records, profile["requirements"]):
        require(record.get("state") in ("planned", "gap", "not_applicable"), "example cannot claim unobserved satisfaction")
        require(isinstance(record.get("rationale"), str) and bool(record["rationale"].strip()), "missing applicability/gap rationale")
        require(requirement["kind"] != "universal" or record["state"] != "not_applicable", "universal obligation cannot be inapplicable")
    require(records[0]["state"] == "gap", "unpublished profile/release gap must remain explicit")
    return binding


def verify(snapshot):
    root = snapshot.resolve()
    manifest = load_json(root / "snapshot-manifest.json")
    require(manifest.get("artifact_schema") == "craig-architecture-diagnostic-snapshot-v1", "unsupported snapshot format")
    revision = manifest.get("source_commit")
    require(isinstance(revision, str) and SHA.fullmatch(revision), "snapshot must identify a full source commit")
    require(manifest.get("is_release") is False and manifest.get("collection_version") is None, "diagnostic snapshot is not a release")
    rows = manifest.get("files")
    require(isinstance(rows, list) and rows, "missing snapshot inventory")
    declared = {}
    for row in rows:
        require(isinstance(row, dict), "invalid snapshot file row")
        name = row.get("path")
        safe_path(root, name)
        require(name not in declared and name != "snapshot-manifest.json", "duplicate/self-referential snapshot path")
        require(row.get("origin") == ("derived-catalog" if name == "catalog.json" else "source"), "invalid file origin")
        require(name == "catalog.json" or selected(name), "excluded authoring artifact in consumer snapshot")
        declared[name] = {k: row.get(k) for k in ("bytes", "sha256")}
    require(inventory(root) == declared, "snapshot inventory or file hash mismatch")
    profile = check_profile(root)
    project = root.parent
    check_binding(project, profile, revision)
    _, errors = validate(project, check_catalog=False)
    require(not errors, "example document closure failed: " + "; ".join(errors[:8]))
    return manifest


def project_markdown(identifier, title, sections):
    return (f"---\nid: {identifier}\ntitle: {title}\nsummary: A self-contained illustrative adoption pilot.\n"
            "doc_class: authoritative\ntemplate_refs:\n  metadata: base_metadata@1.0.0\n"
            "  content: authoritative_content@1.0.0\nstatus: active\ncreated: 2026-12-02\n"
            "last_reviewed: 2026-12-02\nowners: [example-project-owner]\ntags: [example]\n"
            "related: []\nsupersedes: []\n---\n\n# " + title + "\n\n" +
            "\n\n".join("## " + k + "\n\n" + v for k, v in sections.items()) + "\n")


def make_project(project, profile, revision):
    (project / "src").mkdir(); (project / "tests").mkdir()
    (project / "src/counts.py").write_text('''"""Pure quantities; no identity, persistence, I/O or prescribed class hierarchy."""
def total_count(values):
    total = 0
    for value in values:
        if type(value) is not int:
            raise TypeError("count must be an integer")
        if value < 0:
            raise ValueError("count must be nonnegative")
        total += value
    return total
''', encoding="utf-8", newline="\n")
    (project / "tests/test_counts.py").write_text('''import unittest
from src.counts import total_count

class CountTests(unittest.TestCase):
    def test_empty_and_combined(self):
        self.assertEqual(0, total_count([]))
        self.assertEqual(7, total_count([0, 3, 4]))
    def test_negative_rejected(self):
        with self.assertRaises(ValueError): total_count([2, -1])
    def test_external_types_rejected(self):
        for value in (True, "2", 2.0, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError): total_count([value])
''', encoding="utf-8", newline="\n")
    reasons = [
        "Pilot pins a real source commit and the selected profile lifecycle; no collection release version is assigned. No conformance claim.",
        "README and parent contract use the supplied native ontology; inspect project metadata.",
        "Count quantities are values. src/counts.py owns nonnegative integer meaning; no stored state.",
        "The pure function has no outer imports; inspect source before any dependency claim.",
        "There are no external capabilities in the covered counting behavior. Any new I/O needs an explicit boundary.",
        "Integer, boolean, negative and empty cases have defined outcomes and runnable tests; execution is separate.",
        "One parent __ai__.md covers the coherent src/tests subtree; no per-folder boilerplate.",
        "The illustrative project owner is a role placeholder; a real adopter must assign actual authority and acceptance.",
        "Commands and proof limits are supplied. No checks or independent reviews are claimed by generation.",
        "A simple function preserves changeability; new stable concepts require reassessing ownership and contracts.",
        "No enduring identity exists: count inputs are quantities, not continuing participants.",
        "Counting has no participant capacities. Project governance responsibilities are recorded separately from domain models.",
        "No behavior-bearing relationship exists between count quantities.",
        "No consequential history, correction or effective-period behavior is promised.",
        "No persistent coordinated update exists; the function only returns a computed sum.",
        "spec/ is a derived guide copy. Its source commit and file hashes are explicit; refresh deliberately, verify hashes, retain the prior pin on upgrade.",
        "No outgoing communication or committed domain state exists in the covered scope.",
    ]
    binding = dict(artifact_schema="craig-architecture-binding-example-v1", is_example=True,
                   source_repository="https://github.com/craigholland/craig_architecture", source_commit=revision,
                   collection_version=None, profile="core", profile_lifecycle=profile["lifecycle"], conformance="not_claimed",
                   scope=["src/", "tests/", "README.md", "__ai__.md", "binding.example.json", "spec/"],
                   exclusions=["production application behavior", "provider configuration", "published conformance"],
                   accountable_owner="example-project-owner (illustrative; actual assignment required)",
                   obligations=[dict(id=req["id"], state="gap" if i == 0 else "not_applicable" if i >= 10 and i != 15 else "planned", rationale=reasons[i])
                                for i, req in enumerate(profile["requirements"])])
    (project / "binding.example.json").write_text(json.dumps(binding, indent=2) + "\n", encoding="utf-8", newline="\n")
    readme = dict(Purpose="Count nonnegative integer quantities through a pure function.",
                  Scope="Illustrative adoption pilot, covered paths in [binding](binding.example.json). The real pinned guide is in [spec](spec/README.md). No conformance is claimed.",
                  **{"Binding Decisions": f"The source commit is `{revision}`. No collection version is assigned; the core mapping lifecycle is `{profile['lifecycle']}`. Read [adoption routes](spec/docs/Authoritative/Canon/Adoption/README.md) and the [parent contract](__ai__.md).\n\nFrom this project root run `python -m unittest discover -s tests`. To check the snapshot run `python spec/tools/adoption.py verify --snapshot spec` with the pinned checker dependencies installed as described in [tool usage](spec/tools/README.md). These are instructions, not evidence of execution.",
                     "Constraints": "The project owner is illustrative. The binding records all obligations and conditional reasons; plans and gaps are not verified satisfaction.",
                     "Non-Goals": "No service, database, messaging, role hierarchy, framework, release or independent agent trial.",
                     "Related Artifacts": "- [Core profile](spec/profiles/core.md)\n- [Local closure](spec/docs/Authoritative/Canon/Adoption/catalog-and-resolution.md)"})
    contract = dict(Purpose="Own count semantics and the small source/test subtree.", Scope="src/, tests/ and project-level binding/navigation. spec/ is a separate immutable guide snapshot; generated caches are excluded.",
                    **{"Binding Decisions": """### Architectural Rules

Counts are integer quantities >= 0; booleans and other types are rejected. No identity or persistence model is needed. The actual project owner must approve any change in meaning.

### Allowed Dependencies

src/counts.py is pure and has no outer dependencies. Tests use the standard library and the public count function. The guide checker has separate optional development dependencies.

### Public API / Key Exports

`src.counts.total_count(values)` returns the integer sum, raises TypeError for non-integers and ValueError for negative inputs. Empty input returns zero.

### File Index

src/counts.py owns quantity meaning; tests/test_counts.py owns runnable cases; binding.example.json records adoption gaps/applicability; spec/ supplies pinned local guidance.

### Known Gaps / Future-State Notes

No published collection version, real project-owner assignment, independent review or production conformance is established. Profile lifecycle is explicit in the binding.

### Cross-Folder Contracts

Tests call the public function. spec/ remains byte-pinned to the manifest source commit; upgrades compare requirements and regenerate deliberately.

### Verification Contract

From the project root with Python installed run `python -m unittest discover -s tests`. With the guide dependencies installed, run `python spec/tools/adoption.py verify --snapshot spec`. Investigate failures before handoff; new behavior needs meaningful affected checks.

### Verification Evidence

Generation records no execution. Record actual commands, checked commit/snapshot, outcomes, actor, omissions and proof limits separately. Author tests do not establish independent review.
""", "Constraints": "The example's local facts do not weaken adopted core requirements. Planned evidence remains planned.", "Non-Goals": "No invented successful checks or universal model hierarchy.", "Related Artifacts": "- [Project binding](binding.example.json)\n- [Adoption routes](spec/docs/Authoritative/Canon/Adoption/README.md)"})
    for filename, identifier, title, sections in (("README.md", "example-count-project", "Count Project Pilot", readme),
                                                 ("__ai__.md", "example-count-contract", "Count Project Local Contract", contract)):
        (project / filename).write_text(project_markdown(identifier, title, sections), encoding="utf-8", newline="\n")


def git(root, *args, data=None):
    return subprocess.run(["git", "-C", str(root), *args], input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, check=True).stdout


def export(root, revision, output):
    require(isinstance(revision, str) and SHA.fullmatch(revision), "export requires full lowercase 40-hex commit")
    require(not output.exists(), "destination already exists; choose a new directory")
    require(git(root, "cat-file", "-t", revision).strip() == b"commit", "revision must be an existing local commit")
    entries = []
    for raw in git(root, "ls-tree", "-r", "-z", revision).split(b"\0"):
        if not raw:
            continue
        header, path = raw.split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split()
        name = path.decode("utf-8")
        if selected(name):
            require(kind == "blob" and mode in ("100644", "100755"), "unsupported source object/mode")
            entries.append((name, oid))
    require(entries, "empty consumer selection")
    batch = git(root, "cat-file", "--batch", data=("\n".join(oid for _, oid in entries) + "\n").encode("ascii"))
    # Build and validate in a temporary area; a rejected selection creates no destination.
    with tempfile.TemporaryDirectory(prefix="craig-consumer-check-") as temp:
        project = Path(temp) / "project"; spec = project / "spec"; spec.mkdir(parents=True)
        pos = 0
        for name, oid in entries:
            end = batch.index(b"\n", pos)
            actual, kind, length = batch[pos:end].decode("ascii").split()
            require(actual == oid and kind == "blob", "unexpected Git batch object")
            pos = end + 1; size = int(length); data = batch[pos:pos+size]; pos += size + 1
            path = safe_path(spec, name); path.parent.mkdir(parents=True, exist_ok=True); path.write_bytes(data)
        docs, errors = validate(spec, check_catalog=False, allow_catalog_output=True)
        require(not errors, "consumer closure failed: " + "; ".join(errors[:10]))
        (spec / "catalog.json").write_text(catalog_text(docs, spec), encoding="utf-8", newline="\n")
        profile = check_profile(spec)
        files = [dict(path=name, origin="derived-catalog" if name == "catalog.json" else "source", **values)
                 for name, values in sorted(inventory(spec).items())]
        manifest = dict(artifact_schema="craig-architecture-diagnostic-snapshot-v1", source_commit=revision,
                        collection_version=None, is_release=False, files=files)
        (spec / "snapshot-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
        make_project(project, profile, revision)
        verify(spec)
        # Exclusive mkdir preserves a concurrent creator's output. No overwrite/delete.
        output.mkdir(parents=True, exist_ok=False)
        for path in project.rglob("*"):
            relative = path.relative_to(project); target = output / relative
            if path.is_dir():
                target.mkdir(exist_ok=True)
            else:
                with target.open("xb") as destination:
                    destination.write(path.read_bytes())
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "export", "verify"))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--revision")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--snapshot", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "check":
            check_profile(args.root)
        elif args.command == "export":
            require(args.output is not None, "export requires --output")
            export(args.root, args.revision, args.output.resolve())
        else:
            require(args.snapshot is not None, "verify requires --snapshot")
            verify(args.snapshot)
    except (AdoptionError, OSError, ValueError, KeyError, IndexError, TypeError, subprocess.CalledProcessError) as exc:
        print(f"FAIL: {exc}")
        return 1
    print("PASS (local structure/integrity only; no approval, conformance or independent trial)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
