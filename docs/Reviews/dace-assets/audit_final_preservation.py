"""Read-only Git-object audit for the frozen DACE-09 preservation witness."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml


ROOT = Path(__file__).resolve().parents[3]
ORIGINAL = "210a98b3eb50a3675b4005881c3825835dcdc905"
G2 = "d3b35c5ae08ba291e064c56b957e67be12c685df"
BASELINE = "504c5a799099bd6ff293ee232a60400f8faa47cd"
FINAL = "f4a75ba29d4c95b732707593c40e323d1f3237c4"
TREE = "c17fe59cb639197600cd560defabfd0c5c4a489b"
LEDGER = "docs/Planning/initial-release-source-disposition.json"
PASS_A = "docs/Reviews/lighthouse-source-reconciliation.md"
LIGHTHOUSE_WITNESS = "docs/Reviews/lighthouse-source-inputs.json"
MAP = "docs/Reviews/dace-assets/dace-09-final-preservation.json"
APPROVAL = "https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7393100823"
PROPOSAL = "https://github.com/craigholland/craig_architecture/issues/2#issuecomment-7392917356"
SOURCE_CHECKPOINT = "https://github.com/craigholland/craig_architecture/issues/6#issuecomment-7392896252"
FINDINGS = json.loads(r'''{
  "owners": {
    "H01": [
      ["docs/Authoritative/Canon/Persistence/state-ownership-and-projections.md","state-recovery-limits-honestly"],
      "Approved qualified preference, not full-history or universal recovery. Preserve practical recovery constraints and external, retention and lossy exceptions."
    ],
    "H02": [
      ["docs/Authoritative/Canon/DomainModeling/semantic-type-ownership.md","choose-the-owner-by-meaning-and-consumers"],
      "Preserved portable semantic type ownership, boundary translation and genuine private-state exception. No mandatory hierarchy."
    ],
    "H03": [
      ["docs/Authoritative/Canon/Supplements/Python/implementation-standard.md","central-domain-owned-application-errors"],
      "Preserved selected Python rule: centralized application errors with precise failure semantics and boundary translation; no generic hierarchy."
    ],
    "H04": [
      ["docs/Authoritative/Canon/Supplements/Python/implementation-standard.md","consolidated-consuming-application-contracts"],
      "Preserved selected Python rule: consuming-application ownership, cohesive narrow Protocols and explicit behavior/failure documentation."
    ],
    "H05": [
      ["docs/Authoritative/Canon/Persistence/record-identity-standard.md","technical-requirements-in-the-selected-scope"],
      "Preserved the strictly selected record identity rules, separate relationships/business/provider identity and actual UID retention; no automatic UUID selection."
    ],
    "H06": [
      ["docs/Authoritative/Canon/Supplements/Python/implementation-standard.md","absolute-imports-in-production-and-tests"],
      ["docs/Authoritative/Canon/Supplements/Python/implementation-standard.md","google-style-production-docstrings"],
      "Preserved selected absolute imports, meaningful Google-style documentation and its production/test applicability without making Python mandatory."
    ],
    "H07": [
      ["docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md","transaction-ownership-and-resource-lifetime-standard"],
      ["docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md","nested-scopes-read-only-work-and-failure"],
      ["docs/Authoritative/Canon/Supplements/Python/orm-and-migrations.md","transactionsession-mapping-for-the-selected-orm"],
      "Preserved selected logical ownership and resource lifetime, shared context, read release before external I/O, fresh revalidation, cleanup and unknown commits; separate SQLite/SQLAlchemy mapping, no provider atomicity."
    ],
    "H08": [
      ["examples/python/README.md","owned-surfaces-and-claims"],
      "Preserved bounded executable alignment fixture. C01 fixes fixture behavior, not normative meaning; #16 checked the local installed fixture/migration, not another dialect, runtime or production."
    ],
    "H09": [
      ["examples/local-contract-diagnostics/README.md","try-it-on-disposable-fixtures"],
      ["docs/Authoritative/Canon/Architecture/LocalContracts/adoption-and-automation.md","choose-automation-by-claim"],
      "Optional read-only candidate/stamp/import diagnostics; deliberately no executor, writeback, automatic authority, mandatory gate or proof from stamps."
    ],
    "H10": [
      ["examples/single-contributor-workflow.md","optional-feature-pr-delivery"],
      "Optional one-PR recipe, includes authorized early draft after coherent slice and assembled verification before readiness; no compulsory ladder, provider or universal pause."
    ],
    "H11": [
      ["docs/Authoritative/Canon/AgenticDevelopment/capability-catalog.md","diagnose-recover-and-rework"],
      "Optional diagnosis/recovery/review methods; preserve failure, reproduce before attribution, and separate confidence from severity. No host skill or role framework."
    ],
    "H12": [
      ["examples/review-and-rework.md","subject-criteria-and-evidence"],
      ["examples/review-and-rework.md","finding-and-rework"],
      "Optional fictional disposition with subject-bound evidence and stale-evidence refresh ownership; no new QA schema, hosted provider or independent trial claim."
    ],
    "H13": [
      ["docs/Authoritative/Canon/Supplements/Python/orm-and-migrations.md","selectable-generated-revision-origin-policy"],
      "Approved opt-in origin policy for explicitly covered migrations. Generator creates revision file/ID; reviewed edits allowed; reset remains separately authorized. No implied selection by tool or stack."
    ],
    "H14": [
      ["docs/Authoritative/Canon/Supplements/Python/README.md","binding-decisions"],
      ["docs/Authoritative/Canon/Supplements/Python/packages-and-contracts.md","binding-decisions"],
      "Already-present proportionate size/cohesion and configured tools/packaging conventions surfaced; no exact size gate, mandatory stack or new meaning."
    ]
  },
  "targeted": {
    "H01": [
      ["9028db66ce19be88afa33b947b637d08265def42","566–583",["oldcoots"]],
      ["b4979c92eb7c6977f258f545dbcfeca575fccc54","130–132",["lighthouse"]]
    ],
    "H09": [
      ["68042d860472fa4e6b1b8f0d601c2a8abd08d18f","139–169,184–226,299–335",["oldcoots","context-atlas"]],
      ["ccd9c702d7448f73425fb4161051044064e95843","89–161,180–203",["oldcoots","context-atlas"]],
      ["3cac862a6e5a37cfc412e7d9c8fe28407d6afd80","34–92,103–176",["oldcoots","context-atlas"]]
    ],
    "H10": [
      ["60e3af8b9b08741faaa03893ab859ae313a9a712","186–238",["oldcoots"]],
      ["44a2f2864c1d4aca3009246dd0e7f67e42293a55","75–274",["oldcoots"]]
    ],
    "H11": [
      ["e4dc28ced06a0a77be4987b4b4c9fa4aff71bd03","49–100",["oldcoots"]],
      ["e6774d1ab3190fe96a6b8aa7a3c9184554e60e37","54–109",["oldcoots"]],
      ["57723ed826479150a6461c012e3402a7421a1f7b","51–100",["oldcoots"]],
      ["4d1081fe38f8db8da5b9c2634bd4435925b38337","42–94",["oldcoots"]]
    ],
    "H12": [
      ["f4b27e8a2f41c4985d321b72b476d897f6755653","77–191",["oldcoots"]],
      ["5e5f5e852d11743fc2c19906c0db349b89d27626","172–221,276–311,366–402",["oldcoots"]]
    ],
    "H13": [
      ["dcef0130e35c745bdc528e6d7ce29ab698c0b401","25–154",["oldcoots"]]
    ],
    "H14": [
      ["906f3a438cd8fc40b71b5f534bdb603bb0268577","380–462",["oldcoots"]],
      ["c0c743a2ddd4c875549f8c6ea95d50215b40d8e7","104–118",["lighthouse"]]
    ]
  }
}''')


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def git(*args, data=None):
    return subprocess.check_output(["git", *args], cwd=ROOT, input=data)


def tree(revision):
    result = {}
    for row in git("ls-tree", "-r", "-z", revision).split(b"\0"):
        if not row:
            continue
        value, path = row.decode("utf-8").split("\t", 1)
        mode, kind, blob = value.split()
        require(kind == "blob", f"Unexpected tracked object at {path}")
        result[path] = (mode, blob)
    return result


def read_blobs(objects):
    expected = sorted(objects)
    raw = git("cat-file", "--batch", data=("\n".join(expected) + "\n").encode())
    stream = io.BytesIO(raw)
    result = {}
    for blob in expected:
        name, kind, size = stream.readline().decode().split()
        require(name == blob and kind == "blob", f"Wrong raw object for {blob}")
        data = stream.read(int(size))
        require(len(data) == int(size) and stream.read(1) == b"\n", f"Incomplete raw object {blob}")
        result[blob] = data
    require(not stream.read(), "Unparsed object data")
    return result


def declared_md(path, entry, blobs):
    if not path.endswith(".md") or entry is None:
        return None
    text = blobs[entry[1]].decode("utf-8-sig").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None
    require("\n---\n" in text[4:], f"Unclosed front matter: {path}")
    data = yaml.safe_load(text[4:].split("\n---\n", 1)[0]) or {}
    require(isinstance(data, dict), f"Unexpected document metadata: {path}")
    fields = [data.get("id"), data.get("doc_class")]
    return fields if any(field is not None for field in fields) else None


def first_parent_changes():
    transitions = defaultdict(list)
    merges = {}
    parent = ORIGINAL
    log = git("log", "--first-parent", "--reverse", "--format=%H%x09%s", f"{ORIGINAL}..{FINAL}")
    for line in log.decode().splitlines():
        commit, subject = line.split("\t", 1)
        match = re.search(r"\(#(\d+)\)$|^Merge pull request #(\d+)\b", subject)
        require(match is not None, f"No scoped PR association for {commit}")
        pr = "#" + (match.group(1) or match.group(2))
        require(pr not in merges, f"Duplicate PR in pinned history: {pr}")
        merges[pr] = {"commit": commit, "subject": subject}
        for path in git("diff-tree", "--no-renames", "-r", "--name-only", "-z", parent, commit).decode().split("\0"):
            if path:
                transitions[path].append(pr)
        parent = commit
    require(parent == FINAL and list(merges) == [f"#{n}" for n in range(19, 32)],
            "Unexpected integration sequence")
    return transitions, merges


def protected(prefix, subject, old, final, count):
    paths = sorted(p for p in old if p.startswith(prefix))
    require(len(paths) == count, f"Wrong preserved-set size for {subject}: {len(paths)}")
    require(all(final.get(p) == old[p] for p in paths), f"Changed protected path at {subject}")
    return paths


def resolve_findings(ledger):
    entries = {x["source_id"]: x for x in ledger["entries"]}
    sources = json.loads(git("show", f"{ORIGINAL}:{LIGHTHOUSE_WITNESS}"))["sources"]
    body = git("show", f"{ORIGINAL}:{PASS_A}").decode("utf-8")
    result = {}
    for n in range(1, 15):
        finding = f"H{n:02d}"
        *owners, treatment = FINDINGS["owners"][finding]
        ranges = defaultdict(list)
        if 2 <= n <= 8:
            # Carry the exact S1-S5 locators from the existing Pass A assessment.
            lines = [line.split("|")[2] for line in body.splitlines()
                     if re.match(rf"^\| {finding}[:. ]", line)]
            require(lines, f"Missing historical matrix row for {finding}")
            for line in lines:
                for index, span in re.findall(r"\bS([1-5]):([0-9][0-9,–-]*)", line):
                    source = sources[int(index) - 1]
                    source_id = source["source_id"]
                    require(entries[source_id]["git_blob"] == source["git_blob"], f"Pass A source mismatch: {source_id}")
                    span = span.rstrip(",")
                    if span not in ranges[source_id]:
                        ranges[source_id].append(span)
            provenance = PASS_A + "#requirement-level-reconciliation-matrix"
        else:
            for blob, span, repositories in FINDINGS["targeted"][finding]:
                matches = [x for x in entries.values()
                           if x.get("git_blob") == blob and x.get("repository") in repositories]
                require(Counter(x["repository"] for x in matches) == Counter(repositories),
                        f"Target source identity not unique: {finding} / {blob}")
                for match in matches:
                    ranges[match["source_id"]].append(span)
            provenance = SOURCE_CHECKPOINT
        require(ranges, f"No exact source references for {finding}")
        rows = []
        for source_id, spans in sorted(ranges.items()):
            source = entries[source_id]
            rows.append({k: source[k] for k in ("source_id", "commit", "git_blob")} | {"ranges": spans})
        decision = ({"H01": "A/#27", "H13": "B/#28"}.get(finding))
        if decision:
            decision = {"scope": decision, "approval": APPROVAL, "proposal": PROPOSAL}
        result[finding] = {"owners": [p + "#" + h for p, h in owners], "disposition": treatment,
                           "provenance": provenance, "sources": rows}
        if decision:
            result[finding]["decision"] = decision
    return result


def build_witness():
    require(git("rev-parse", FINAL + "^{tree}").decode().strip() == TREE, "Wrong frozen guide tree")
    original, g2, baseline, final = (tree(s) for s in (ORIGINAL, G2, BASELINE, FINAL))
    require(len(original) == 296 and original.keys() <= final.keys(), "Original paths were lost")
    require(all(final[p][0] == row[0] for p, row in original.items()), "An original file mode changed")
    old_reviews = protected("docs/Reviews/", ORIGINAL, original, final, 87)
    g2_reviews = protected("docs/Reviews/", G2, g2, final, 100)
    trial = protected("docs/Reviews/dace-assets/dace-11a-", BASELINE, baseline, final, 106)
    require(original[LEDGER] == final[LEDGER], "Source ledger changed")
    ledger_raw = git("cat-file", "blob", original[LEDGER][1])
    ledger = json.loads(ledger_raw)
    require(len(ledger["entries"]) == 395 and len({e["source_id"] for e in ledger["entries"]}) == 395,
            "Wrong source evidence count")
    governing = {
        "docs/Authoritative/Identity/core-profile-obligations.md",
        "docs/Authoritative/Identity/approval-and-deviation-policy.md",
        "docs/Authoritative/Identity/initial-profile-and-version-policy.md",
        "docs/Authoritative/Canon/Persistence/record-identity-standard.md",
        "docs/Authoritative/Canon/Persistence/transactions-and-concurrency.md",
        "docs/Authoritative/Canon/Supplements/Python/implementation-standard.md",
    } | {p for p in original if p.startswith(("profiles/", "docs/Authoritative/Canon/Ontology/"))}
    require(all(final[p] == original[p] for p in governing), "A protected rule owner changed")

    objects = {row[1] for t in (original, final) for path, row in t.items() if path.endswith(".md")}
    blobs = read_blobs(objects)
    touched, merges = first_parent_changes()
    rows = []
    counts = Counter()
    changed_md_paths = []
    cols = ["original_path", "current_path", "original_blob", "current_blob", "original_mode", "current_mode",
            "original_id_class", "current_id_class", "status", "integrating_prs"]
    for path, new in sorted(final.items()):
        old = original.get(path)
        status = "added" if old is None else "retained" if old == new else "changed"
        counts[status] += 1
        old_md = declared_md(path, old, blobs)
        new_md = declared_md(path, new, blobs)
        if old is not None:
            require(old_md == new_md, f"Original declared ID or class changed: {path}")
            if status == "changed" and path.endswith(".md"):
                require(old_md and all(old_md), f"Changed original Markdown has missing ID/class: {path}")
                changed_md_paths.append(path)
        owners = touched.get(path, [])
        if status in ("added", "changed"):
            require(owners, f"No path-change provenance for {path}")
        rows.append([path if old else None, path, old[1] if old else None, new[1],
                     old[0] if old else None, new[0], old_md, new_md, status, owners])
    require(len(changed_md_paths) == 46, "Not all 46 changed original Markdown paths accounted for")
    coverage = resolve_findings(ledger)
    for finding in coverage.values():
        for location in finding["owners"]:
            require(location.split("#", 1)[0] in final, f"Missing owner: {location}")
    return {
        "scope": "Maintainer review witness only. Empty PR lists mean original frozen content with no first-parent path changes in DACE, not original authorship.",
        "subjects": {"original": ORIGINAL, "g2": G2, "frozen_baseline": BASELINE, "guide": FINAL, "guide_tree": TREE},
        "counts": {"original_paths": len(original), "final_paths": len(final), **dict(counts),
                   "changed_original_markdown_ids_classes_retained": len(changed_md_paths),
                   "original_review_paths_preserved": len(old_reviews), "g2_review_paths_preserved": len(g2_reviews),
                   "baseline_trial_prefixed_paths_preserved": len(trial), "ledger_rows_preserved": len(ledger["entries"])},
        "ledger": {"path": LEDGER, "blob": original[LEDGER][1], "sha256": hashlib.sha256(ledger_raw).hexdigest(),
                   "source_sets": ledger["source_sets"]},
        "protected_rule_paths": sorted(governing),
        "integrating_prs": merges,
        "changed_original_markdown_paths": changed_md_paths,
        "path_columns": cols,
        "paths": rows,
        "historical_findings": coverage,
    }


def render(doc):
    # One row per path allows stable, bounded diffs rather than multi-line maps.
    rows = doc.pop("paths")
    if doc:
        text = json.dumps(doc, indent=2, ensure_ascii=True)[:-2]
        text += ',\n  "paths": [\n'
    return (text + ",\n".join("    " + json.dumps(row, ensure_ascii=True, separators=(",", ":")) for row in rows)
            + "\n  ]\n}\n").encode()


def checkout_eol():
    """Separate non-portable checkout observations from raw preservation."""
    baseline_tree = tree(G2)
    guide_tree = tree(FINAL)
    checked = protected("docs/Reviews/", G2, baseline_tree, guide_tree, 100)
    blobs = read_blobs({guide_tree[name][1] for name in checked})
    differences = []
    for name in checked:
        work = (ROOT / name).read_bytes()
        raw = blobs[guide_tree[name][1]]
        if work == raw:
            continue
        require(work.replace(b"\r\n", b"\n") == raw.replace(b"\r\n", b"\n"),
                f"Non-EOL difference in worktree review: {name}")
        differences.append({"path": name, "raw_sha256": hashlib.sha256(raw).hexdigest(),
                            "checkout_sha256": hashlib.sha256(work).hexdigest()})
    print(json.dumps({"checkout_only_eol": differences}, indent=2), file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare to the committed witness instead of printing JSON")
    parser.add_argument("--checkout-eol", action="store_true", help="report local review-file newline variants separately")
    args = parser.parse_args()
    doc = build_witness()
    counts = doc["counts"]
    output = render(doc)
    if args.check:
        require(output == (ROOT / MAP).read_bytes().replace(b"\r\n", b"\n"), "Witness differs from pinned Git objects")
        print(json.dumps(counts, sort_keys=True), file=sys.stderr)
    else:
        sys.stdout.buffer.write(output)
    if args.checkout_eol:
        checkout_eol()
