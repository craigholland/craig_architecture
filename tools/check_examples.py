"""Read-only validation of the guide's explicitly illustrative evidence packet."""
from pathlib import Path
import argparse
import hashlib
import json
import math
from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError


def strict_json(raw: bytes):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result
    def invalid(value):
        raise ValueError(f"non-finite JSON number: {value}")
    def finite(value):
        parsed = float(value)
        if not math.isfinite(parsed):
            invalid(value)
        return parsed
    return json.loads(raw.decode("utf-8"), object_pairs_hook=pairs, parse_constant=invalid, parse_float=finite)


def digest(raw: bytes, basis: str) -> str:
    if basis == "canonical-json":
        raw = (json.dumps(strict_json(raw), sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    elif basis == "normalized-text":
        raw = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
    elif basis != "raw-bytes":
        raise ValueError("unknown digest basis")
    return hashlib.sha256(raw).hexdigest()


def aggregate(checks):
    if any(c["result"] == "fail" for c in checks):
        return "fail"
    if any(c["required"] and c["result"] != "pass" for c in checks):
        return "blocked"
    return "pass"


def semantic_errors(evidence, finalization, raw):
    errors = []
    if evidence["aggregate"] != aggregate(evidence["checks"]):
        errors.append("aggregate contradicts observed/required check results")
    for c in evidence["checks"]:
        if (c["result"] == "pass" and c["exit_code"] != 0) or (c["result"] == "fail" and c["exit_code"] in (None, 0)):
            errors.append("check result contradicts exit code")
        if c["result"] in ("skipped", "blocked") and (c["exit_code"] is not None or not c["reason"]):
            errors.append("non-execution must have null exit code and an explicit reason")
    if evidence["review"]["status"] == "not_performed" and (evidence["review"]["passes"] or evidence["review"]["findings"]):
        errors.append("unperformed review cannot claim passes/findings")
    if finalization["evidence_id"] != evidence["evidence_id"] or finalization["checked_head"] != evidence["checked_head"]:
        errors.append("finalization subject does not match evidence")
    if finalization["evidence_digest"] != digest(raw, finalization["digest_basis"]):
        errors.append("finalization evidence digest mismatch")
    delta = finalization["delta"]
    paths = [d["path"] for d in delta]
    if len(paths) != len(set(paths)):
        errors.append("duplicate delta path")
    for d in delta:
        p = Path(d["path"])
        if p.is_absolute() or ".." in p.parts or "\\" in d["path"] or ":" in d["path"]:
            errors.append("delta paths must be repository-relative POSIX paths")
        if d["classification"] == "evidence" and not d["path"].startswith("examples/evidence/"):
            errors.append("evidence classification is outside example allowlist")
    rerun = any(d["classification"] == "implementation" or (d["classification"] == "documentation" and not d["reviewed"]) for d in delta)
    if finalization["rerun_required"] != rerun:
        errors.append("rerun decision contradicts later delta")
    if finalization["observed_head"] == finalization["checked_head"] and delta:
        errors.append("equal heads cannot claim a changed-path delta")
    if finalization["observed_head"] != finalization["checked_head"] and not delta:
        errors.append("different illustrative heads need an explicit delta")
    return errors


def validate(root):
    folder = root/"examples"/"evidence"
    evidence_raw = (folder/"checks.example.json").read_bytes()
    evidence = strict_json(evidence_raw)
    finalization = strict_json((folder/"finalization.example.json").read_bytes())
    errors = []
    for name, instance in (("checks", evidence), ("finalization", finalization)):
        schema = strict_json((folder/(name+".schema.json")).read_bytes())
        # Only self-contained schemas are supported; never resolve remote/local refs.
        def has_reference(value):
            if isinstance(value, dict):
                return any(k in {"$ref", "$dynamicRef", "$recursiveRef"} or has_reference(v) for k, v in value.items())
            return isinstance(value, list) and any(has_reference(v) for v in value)
        if has_reference(schema):
            raise ValueError("example schemas must be self-contained without $ref")
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            raise ValueError("unsupported example schema dialect")
        Draft202012Validator.check_schema(schema)
        errors.extend(f"{name}: {e.message}" for e in Draft202012Validator(schema).iter_errors(instance))
    if not errors:
        errors.extend(semantic_errors(evidence, finalization, evidence_raw))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        errors = validate(args.root.resolve())
    except (OSError, ValueError, TypeError, KeyError, SchemaError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error)
    print("PASS (illustrative schemas/consistency only; no commands executed)" if not errors else "FAIL")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
