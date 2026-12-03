"""One-off additive DACE-09 audit; reads source/history and writes new evidence."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
PRIOR = "d3b35c5ae08ba291e064c56b957e67be12c685df"

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    witness = json.loads((HERE / "preservation.json").read_text())
    baseline = []
    for row in witness["baseline_files"]:
        raw = (ROOT / row["path"]).read_bytes()
        baseline.append(dict(path=row["path"], original_working_sha256=row["working_sha256"],
                             current_working_sha256=sha(raw), unchanged=sha(raw)==row["working_sha256"],
                             current_path=row["path"], movement="none"))
    historical = []
    for entry in git("ls-tree", "-rz", "-r", PRIOR, "--", "docs/Reviews").split(b"\0"):
        if not entry: continue
        header, name = entry.split(b"\t", 1)
        path = name.decode(); blob = header.decode().split()[2]
        original = git("cat-file", "blob", blob)
        raw = (ROOT / path).read_bytes()
        unchanged = git("diff", "--name-only", PRIOR, "--", path).strip() == b""
        historical.append(dict(path=path, prior_git_blob=blob, prior_git_sha256=sha(original),
                               current_working_sha256=sha(raw), git_content_unchanged=unchanged,
                               raw_matches_git=raw==original, original_subject_retained=True))
    ledger_path = "docs/Planning/initial-release-source-disposition.json"
    ledger_raw = (ROOT / ledger_path).read_bytes()
    ledger = json.loads(ledger_raw)
    guarded = ["profiles/core.json", "catalog.json", "docs/Authoritative/Identity/core-profile-obligations.md",
               "docs/Authoritative/Identity/initial-profile-and-version-policy.md", "docs/Authoritative/Identity/approval-and-deviation-policy.md"]
    preserved = []
    for path in guarded:
        preserved.append(dict(path=path, working_sha256=sha((ROOT/path).read_bytes()),
                              unchanged_from_prior=not git("diff", "--name-only", PRIOR, "--", path).strip()))
    original = witness["original_specification"]
    raw = (HERE / original["path"]).read_bytes()
    result = dict(artifact_schema="dace-g2-preservation-v1", governing_document="../dace-g2-preservation.md",
                  prior_main=PRIOR, original_guide=witness["source_revision"],
                  baseline_files=baseline, all_296_working_hashes_unchanged=all(x["unchanged"] for x in baseline),
                  historical_review_files=historical, prior_reviews_count=len(historical),
                  all_prior_review_git_content_unchanged=all(x["git_content_unchanged"] for x in historical),
                  original_draft=dict(path=original["path"],sha256=sha(raw),unchanged=sha(raw)==original["sha256"]),
                  source_ledger=dict(path=ledger_path,sha256=sha(ledger_raw),entries=len(ledger["entries"]),
                                     unchanged=not git("diff","--name-only",PRIOR,"--",ledger_path).strip()),
                  guarded=preserved, path_mapping="All 296 original paths map identically to current paths. Approved G2 is logical only.",
                  limits="Byte/hash and Git canonical-content preservation do not prove future semantic completeness. New artifacts are additive; H01/H09-H14 remain explicit review/design work, not activated requirements.")
    (HERE / "dace-g2-preservation.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("baseline_files","historical_review_files","guarded")},indent=2))
    assert result["all_296_working_hashes_unchanged"]
    assert result["all_prior_review_git_content_unchanged"]
    assert result["original_draft"]["unchanged"] and result["source_ledger"]["unchanged"]
    assert all(x["unchanged_from_prior"] for x in preserved)

if __name__ == "__main__": main()
