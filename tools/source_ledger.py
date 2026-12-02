"""Validate local coverage records without reading external source repositories."""

from collections import Counter
import json
from pathlib import Path
import re


def validate_sources(root: Path) -> tuple[Counter, list[str]]:
    root = root.resolve()
    path = root / "docs/Planning/initial-release-source-disposition.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return Counter(), [f"source ledger unreadable: {exc}"]
    errors, seen, counts = [], set(), Counter()
    if not isinstance(data, dict) or any(not isinstance(data.get(k), list) for k in ("entries", "source_sets", "allowed_dispositions")):
        return counts, ["source ledger requires entries, source_sets, and allowed_dispositions lists"]
    if data.get("artifact_schema") != "craig-architecture-source-disposition-v1":
        errors.append("unsupported source-disposition format")

    def references(refs, ident, field):
        if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref for ref in refs):
            errors.append(f"{ident}: {field} must be a list of nonempty local references")
            return
        for ref in refs:
            target = (root / ref.split("#", 1)[0]).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(f"{ident}: invalid repository-relative {field}: {ref}")

    governing = data.get("governing_document")
    packages = set()
    if isinstance(governing, str):
        plan = (path.parent / governing).resolve()
        if plan.is_relative_to(root) and plan.is_file():
            packages = set(re.findall(r"^### (WP\d\d)\b", plan.read_text(encoding="utf-8-sig"), re.M))
    if not packages:
        errors.append("missing ledger governing document or work packages")
    source_sets = {}
    for source in data["source_sets"]:
        if not isinstance(source, dict) or not isinstance(source.get("repository"), str) or type(source.get("entry_count")) is not int:
            errors.append("malformed source-set identity/count")
            continue
        name = source["repository"]
        if name in source_sets:
            errors.append(f"duplicate source set: {name}")
        source_sets[name] = source
        actual = sum(isinstance(r, dict) and r.get("repository") == name for r in data["entries"])
        if actual != source["entry_count"]:
            errors.append(f"{name}: entry count mismatch")
    for row in data["entries"]:
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) for k in ("source_id", "repository", "path", "disposition", "rationale")):
            errors.append("malformed source row: required identity/text fields")
            continue
        ident, status = row["source_id"], row["disposition"]
        if ident in seen:
            errors.append(f"duplicate source ID: {ident}")
        seen.add(ident)
        counts[status] += 1
        source = source_sets.get(row["repository"])
        if source is None:
            errors.append(f"{ident}: unknown source set")
        else:
            for key in ("commit", "collection_sha256"):
                if key in source and row.get(key) != source[key]:
                    errors.append(f"{ident}: pinned {key} differs from source set")
        if status not in data["allowed_dispositions"]:
            errors.append(f"{ident}: unsupported disposition")
        references(row.get("destinations"), ident, "destinations")
        references(row.get("review_evidence"), ident, "review_evidence")
        if status != "unassessed" and (not row.get("rationale") or not row.get("review_evidence")):
            errors.append(f"{ident}: completed disposition lacks rationale/evidence")
        if status in {"incorporated", "split", "revised", "superseded", "project-example"} and not row.get("destinations"):
            errors.append(f"{ident}: destination required")
        assessments = row.get("package_assessments", {})
        if not isinstance(assessments, dict):
            errors.append(f"{ident}: package_assessments must be a mapping")
            continue
        for package, assessment in assessments.items():
            label = f"{ident} [{package}]"
            if package not in packages:
                errors.append(f"{label}: unknown work package")
            if not isinstance(assessment, dict) or assessment.get("state") not in ("covered", "pending", "routed") or not isinstance(assessment.get("notes"), str) or not assessment["notes"].strip():
                errors.append(f"{label}: invalid assessment state/notes")
                continue
            state = assessment["state"]
            references(assessment.get("destinations", []), label, "destinations")
            references(assessment.get("review_evidence", []), label, "review_evidence")
            if state in ("covered", "routed") and not assessment.get("review_evidence"):
                errors.append(f"{label}: assessed package lacks review evidence")
            if state == "covered" and not assessment.get("destinations"):
                errors.append(f"{label}: covered package lacks actual destination")
            if state == "pending" and status != "unassessed":
                errors.append(f"{label}: pending package prevents completed whole-source disposition")
    return counts, errors
