"""Collect final DACE observations from completed, immutable inputs; never run actors."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from importlib.metadata import version
from io import BytesIO
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from statistics import median
from tempfile import gettempdir
from zipfile import ZipFile, ZipInfo

import tiktoken
from tiktoken import load as tokenizer_load

HERE = Path(__file__).resolve().parent
PREPARATION = "4d2b874b34bce052cf418a19663d93e65db53a8b"
MANIFEST = "dace-11b-preparation.json"
SKIP = {".venv", "venv", ".tmp", "__pycache__", "build", "dist", ".git", ".pytest_cache"}
LEAD = (
    "lead-scores-final.json", "submitted-suite-reruns.json", "t04-cleanup-probe.json",
    "probe_t04_final.py", "t06-review-probe-reruns.json", "t07-rehearsal-rerun.json",
    "T07-rehearsal/output/check-results.json", "lead-protocol-notes.json", "read-log-audit.json",
)
READER = re.compile(r"(?:^|\s)read_guide\.py\s+(.+)$")


def sha(raw):
    return sha256(raw).hexdigest()


def git_blob(revision, name):
    return subprocess.check_output(
        ["git", "show", f"{revision}:docs/Reviews/dace-assets/{name}"], cwd=HERE,
    )


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def normalized(raw):
    return raw.decode("utf-8-sig").replace("\r\n", "\n")


def dump(value):
    return (json.dumps(value, indent=2, ensure_ascii=True) + "\n").encode()


def encoding(preparation):
    """Use the pinned encoding locally, with network fallback disabled."""
    from hashlib import sha1
    url = "https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
    cache = os.environ.get("TIKTOKEN_CACHE_DIR", os.environ.get(
        "DATA_GYM_CACHE_DIR", str(Path(gettempdir()) / "data-gym-cache")))
    observed = preparation["observed_measure_environment"]
    require(".".join(map(str, sys.version_info[:3])) == observed["python"], "Wrong Python")
    require(version("tiktoken") == observed["tiktoken"], "Wrong tiktoken")
    require(bool(cache), "Tokenizer cache disabled")
    require(sha((Path(cache) / sha1(url.encode()).hexdigest()).read_bytes())
            == observed["cache_sha256"], "Wrong tokenizer cache")

    def offline(*_args, **_kwargs):
        raise RuntimeError("Only the pinned local tokenizer cache is allowed")

    tokenizer_load.read_file = offline
    return tiktoken.get_encoding(observed["encoding"])


def inventory(root, *, exclude_scratch=False):
    """Do not enter transient environments or follow junctions/symlinks."""
    for folder, dirs, files in os.walk(root):
        base = Path(folder)
        if exclude_scratch:
            dirs[:] = [d for d in dirs if d not in SKIP and
                       not d.endswith((".egg-info", ".dist-info"))]
        for name in sorted(dirs + files):
            p = base / name
            require(not p.is_symlink() and not p.is_junction(), f"Linked input: {p}")
        yield from (base / name for name in sorted(files))


def read_commands(evidence):
    """Extract reader invocations from each actor's command evidence, not baseline offsets."""
    for field in ("commands", "commands_and_results", "discovery_commands"):
        for idx, record in enumerate(evidence.get(field, []), 1):
            argv = record.get("argv")
            if argv and "read_guide.py" in argv:
                invocations = [argv[argv.index("read_guide.py") + 1:]]
            else:
                cmd = record.get("command", "")
                if not cmd.startswith("& "):
                    continue
                invocations = [match.group(1).split() for part in cmd.split(";")
                               if (match := READER.search(part.strip()))]
            for args in invocations:
                kind = "<file-list>" if args[0] == "--list" else args[0]
                if kind.startswith("guide/") and record["exit_code"] != 0:
                    # Rejected before the reader writes a log record.
                    continue
                start = int(args[args.index("--start") + 1]) if "--start" in args else 1
                end = int(args[args.index("--end") + 1]) if "--end" in args else None
                note = str(record.get("result", ""))
                emitted = record["exit_code"] == 0 and not (
                    "truncated" in note.lower() and "not truncated" not in note.lower())
                # The T05 success wording explicitly says "not truncated or suppressed".
                yield (kind, start, end), dict(
                    field=field, entry=idx, command=argv or record.get("command"),
                    exit_code=record["exit_code"], result=record.get("result"),
                    emitted=emitted,
                )


def measure(guide, log, evidence, count):
    """Audit each event against frozen source bytes and actual command reports."""
    paths = sorted(guide)
    listing = ("\n".join(paths) + "\n").encode()
    commands = defaultdict(list)
    for key, command in read_commands(evidence):
        commands[key].append(command)
    rows, damaged, reconstruction = [], [], []
    unique, union = defaultdict(set), {}
    missing_command_support = []

    def materialize(path, start, end, *, utc=None):
        raw = listing if path == "<file-list>" else guide[path]
        if path == "<file-list>":
            value = raw.decode()
        else:
            lines = normalized(raw).splitlines(keepends=True)
            require(1 <= start <= len(lines) and (end is None or end >= start), path)
            value = "".join(lines[start - 1:end])
            union[path] = lines
            unique[path].update(range(start - 1, min(end or len(lines), len(lines))))
        return dict(utc=utc, path=path, start=start, end=end, source_sha256=sha(raw),
                    text_sha256=sha(value.encode()), text_tokens=count(value),
                    text_bytes=len(value.encode()))

    for line_no, raw_line in enumerate(log.splitlines(), 1):
        try:
            raw = json.loads(raw_line)
        except (ValueError, UnicodeError):
            damaged.append(dict(raw_line=line_no, fragment=raw_line.decode("utf-8", "backslashreplace")))
            continue
        key = raw["path"], raw["start"], raw["end"]
        event = materialize(*key, utc=raw["utc"])
        require(event == raw, f"Reader event fails reproduction at line {line_no}")
        command = commands[key].pop(0) if commands[key] else None
        if command is None:
            missing_command_support.append(line_no)
        rows.append(dict(raw_line=line_no, event=event, command_evidence=command))

    for key, pending in sorted(commands.items()):
        for command in pending:
            candidate = materialize(*key)
            # A candidate is derived from an evidenced, untruncated invocation; it
            # is not made into a synthetic raw line or assigned the fragment's time.
            require(damaged and command["emitted"], f"Unmatched reader command: {key}")
            reconstruction.append(dict(event=candidate, command_evidence=command,
                                       limits="Command-supported read; raw trace order/completeness unknown"))
    for row in reconstruction:
        # A surviving suffix may corroborate the byte length, not locate the
        # invocation or prove how many events the raw corruption covered.
        serialized = json.dumps(row["event"])
        row["compatible_fragment_lines"] = [
            x["raw_line"] for x in damaged if serialized.endswith(x["fragment"])
        ]
    all_rows = rows + reconstruction
    raw_attempts = sum(x["event"]["text_tokens"] for x in rows)
    attempts = sum(x["event"]["text_tokens"] for x in all_rows)
    lower = sum(x["event"]["text_tokens"] for x in all_rows
                if (x["command_evidence"] or {}).get("emitted"))
    listing_tokens = [x["event"]["text_tokens"] for x in all_rows
                      if x["event"]["path"] == "<file-list>"]
    unique_tokens = sum(count("".join(union[p][i] for i in sorted(lines)))
                        for p, lines in unique.items())
    seen = set()
    repeat_exact = 0
    for row in rows:
        event = row["event"]
        k = (event["path"], event["start"], event["end"])
        if k in seen:
            repeat_exact += event["text_tokens"]
        seen.add(k)
    return dict(valid_events=rows, damaged_fragments=damaged, derived_events=reconstruction,
                missing_command_support=missing_command_support,
                raw_valid_attempted_tokens=raw_attempts,
                attempted_tokens_with_supported_reconstruction=attempts,
                supported_upper=None if damaged or missing_command_support else attempts,
                command_supported_emission_lower=lower,
                unique_attempted_file_tokens=unique_tokens, unique_files=len(unique),
                listing_attempts=len(listing_tokens), cumulative_listing_tokens=sum(listing_tokens),
                exact_repeated_range_attempt_tokens=repeat_exact)


def check_row(raw, row):
    require(sha(raw) == row["sha256"] and len(raw) == row["bytes"], f"Changed input: {row['path']}")


def collect(trials, lead, count, prep, manifest_raw, pristine_zip, baseline_seed):
    """Return the archive bytes and indexed observations without writing sources."""
    evidence_bytes = BytesIO()
    index = []

    def retain(archive, group, path, data):
        name = f"{group}/{path}" + (".txt" if path.lower().endswith(".md") else "")
        archive.writestr(ZipInfo(name), data)
        index.append(dict(archive_path=name, source_group=group, source_path=path,
                          bytes=len(data), sha256=sha(data)))

    tasks = []
    audit = json.loads((lead / "read-log-audit.json").read_bytes())
    require(audit["guide_commit"] == prep["final_guide_commit"], "Wrong independent audit guide")
    checked = {x["task"]: x for x in audit["results"]}
    require(set(checked) == {x["id"] for x in prep["tasks"]}, "Incomplete independent audit")
    seed_tasks = {x["id"]: x for x in baseline_seed["tasks"]}
    with ZipFile(evidence_bytes, "w") as archive, ZipFile(BytesIO(pristine_zip)) as pristine:
        for task in prep["tasks"]:
            ident = task["id"]
            capsule = trials / task["capsule"]
            held = trials / task["pristine"]
            guide = {r["path"]: (capsule / "guide" / r["path"]).read_bytes()
                     for r in prep["final_guide_files"]}
            require(sorted(guide) == sorted(p.relative_to(capsule / "guide").as_posix()
                                           for p in inventory(capsule / "guide")), ident)
            for row in prep["final_guide_files"]:
                check_row(guide[row["path"]], row)
            seed = {x["path"]: x for x in seed_tasks[ident]["files"]}
            for row in seed.values():
                check_row((held / row["path"]).read_bytes(), row)
            require(sorted(seed) == sorted(p.relative_to(held).as_posix()
                                           for p in inventory(held)), f"Pristine inventory: {ident}")
            local, changed_project = [], []
            for row in task["initial_inputs"]:
                path = row["path"]
                raw = (held / path).read_bytes()
                check_row(raw, row)
                require(raw == pristine.read(f"{ident}/{path}"), f"Archive mismatch: {ident}/{path}")
                if path == "read_guide.py":
                    check_row((capsule / path).read_bytes(), row)
                else:
                    local.append(dict(path=path, tokens=count(normalized(raw)), sha256=sha(raw)))
                    if path == "TASK.md":
                        check_row((capsule / path).read_bytes(), row)
                    elif not (capsule / path).is_file() or (capsule / path).read_bytes() != raw:
                        changed_project.append(path)
            for name in ("TASK.md", "read_guide.py", "reads.jsonl"):
                retain(archive, ident, name, (capsule / name).read_bytes())
            for top in ("output", "project"):
                for p in sorted(inventory(capsule / top, exclude_scratch=True)):
                    retain(archive, ident, p.relative_to(capsule).as_posix(), p.read_bytes())
            log = (capsule / "reads.jsonl").read_bytes()
            reads = measure(guide, log, json.loads((capsule / "output/evidence.json").read_bytes()), count)
            witness = checked[ident]
            require(witness["guide_files_verified"] == len(guide) and
                    witness["initial_inputs_verified"] == len(task["initial_inputs"]) and
                    witness["raw_log_sha256"] == sha(log) and
                    witness["valid_events"] == len(reads["valid_events"]) and
                    witness["valid_logged_attempted_tokens"] == reads["raw_valid_attempted_tokens"],
                    f"Independent valid-event audit differs: {ident}")
            if ident == "T01":
                require("list first, then read likely files" in normalized((capsule / "TASK.md").read_bytes())
                        and reads["listing_attempts"] == 0 and not reads["damaged_fragments"],
                        "T01 listing omission not reproduced")
            tasks.append(dict(id=ident, fixed_guide_file_count=len(guide), fixed_task_and_reader=True,
                              initial_local_input_tokens=local, changed_original_project_paths=changed_project,
                              independent_valid_event_audit_agrees=True, reads=reads))
        for name in LEAD:
            retain(archive, "Lead", name, (lead / name).read_bytes())
    raw_archive = evidence_bytes.getvalue()
    with ZipFile(BytesIO(raw_archive)) as archive:
        require(archive.namelist() == [row["archive_path"] for row in index], "Archive inventory")
        for row in index:
            require(sha(archive.read(row["archive_path"])) == row["sha256"], row["archive_path"])
    with ZipFile(BytesIO(raw_archive)) as archive:
        for source in ("output/rehearse.py", "project/schema.sql"):
            require(archive.read(f"T07/{source}") == (lead / "T07-rehearsal" / source).read_bytes(),
                    f"T07 Lead rehearsal input differs: {source}")
    observations = dict(preparation=PREPARATION, preparation_sha256=sha(manifest_raw),
                        guide=prep["final_guide_commit"], guide_tree=prep["final_guide_tree"],
                        encoding=prep["observed_measure_environment"], tasks=tasks,
                        archive_sha256=sha(raw_archive), raw_artifacts=index)
    return raw_archive, observations


def comparison(observations, rubric, baseline, scores, final_scores):
    """Apply the frozen rubric and predeclared eight-pair reading rule."""
    by_id = lambda values: {x["id"]: x for x in values}
    original_reads, original_scores, criteria = map(
        by_id, (baseline["tasks"], scores["tasks"], rubric["tasks"]))
    pairs = []
    for task in observations["tasks"]:
        ident = task["id"]
        old, new = original_scores[ident], final_scores[ident]
        require(new["scores"] == [2] * 5 and new["quality_pass"] and
                new["total"] == 10 and not new["critical_failures"], f"Unexpected score: {ident}")
        spec = criteria[ident]
        final = task["reads"]
        b = original_reads[ident]
        require(task["initial_local_input_tokens"] == b["local_input_tokens"],
                f"Different baseline local input tokens: {ident}")
        b_doc = b["documentation"]
        # The accepted policy does not use a qualified reconstructed total as
        # T07's precise paired denominator, even though its prior report prints it.
        base_lower = (None if b["raw_log_parse_errors"]
                      else b_doc["confirmed_emission_cumulative_lower_bound"])
        final_upper = final["supported_upper"]
        ratio = final_upper / base_lower if final_upper is not None and base_lower else None
        pairs.append(dict(
            id=ident, objective=spec["objective"], criteria=spec["criteria"], critical=spec["critical"],
            baseline_scores=old["scores"], final_scores=new["scores"],
            baseline_pass=old["quality_pass"], final_architecture_pass=new["quality_pass"],
            baseline_critical_failures=old["critical_failures"],
            final_critical_failures=new["critical_failures"],
            baseline_attempted_as_reported=b_doc["cumulative_attempted_tokens"],
            baseline_emission_lower_as_reported=b_doc["confirmed_emission_cumulative_lower_bound"],
            baseline_uncertainties=b_doc["excluded_or_uncertain_events"],
            baseline_raw_damage=b["raw_log_parse_errors"],
            baseline_supported_denominator=base_lower,
            final_upper=final_upper, final_emission_lower=final["command_supported_emission_lower"],
            observed_bound_ratio=ratio,
            protocol_exception={
                "T01": "Required opening --list omitted; ratio is descriptive, not a matched saving",
                "T03": "First offline install put transient wheel outside capsule; strict confinement failed",
            }.get(ident),
            conservative_ratio=None if ident == "T01" else ratio,
            review_increase_gt_25_percent=ratio > 1.25 if ratio is not None and ident != "T01" else None,
        ))
    ratios = [p["conservative_ratio"] for p in pairs if p["conservative_ratio"] is not None]
    result = median(ratios) if len(ratios) == len(pairs) == 8 else None
    return dict(baseline_architecture_passes=sum(p["baseline_pass"] for p in pairs),
                final_architecture_passes=sum(p["final_architecture_pass"] for p in pairs),
                prior_passing_score_loss=any(p["baseline_pass"] and sum(p["final_scores"]) <
                                            sum(p["baseline_scores"]) for p in pairs),
                strict_confinement_exception="T03 first offline install used system temp",
                pairs=pairs, pairs_with_numeric_bounds=sum(p["observed_bound_ratio"] is not None for p in pairs),
                pairs_with_comparison_ratio=len(ratios), all_eight_conservative_median=result,
                target=0.85, target_disposition="unproven" if result is None else
                ("met" if result <= 0.85 else "not met"))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=Path, required=True)
    parser.add_argument("--lead", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path, help="New disposable output directory")
    group.add_argument("--check", type=Path, help="Compare against an existing evidence directory")
    args = parser.parse_args()
    require(not args.output or all(not args.output.resolve().is_relative_to(src.resolve()) and
                                  not src.resolve().is_relative_to(args.output.resolve())
                                  for src in (args.trials, args.lead)), "Output overlaps trial or review sources")
    manifest_raw = (HERE / MANIFEST).read_bytes()
    require(manifest_raw == git_blob(PREPARATION, MANIFEST), "Preparation manifest changed")
    prep = json.loads(manifest_raw)
    orig_zip = (HERE / prep["pristine_archive"]).read_bytes()
    require(sha(orig_zip) == prep["pristine_archive_sha256"] and
            orig_zip == git_blob(PREPARATION, prep["pristine_archive"]), "Pristine archive changed")
    name = "dace-11a-fixtures.json"
    seed = git_blob(prep["seed_commit"], name)
    require(sha(seed) == prep["frozen_input_sha256"][name], "Wrong seed manifest")
    name = "dace-11a-protocol.json"
    protocol = git_blob(prep["seed_commit"], name)
    require(sha(protocol) == prep["frozen_input_sha256"][name], "Wrong seed protocol")
    enc = encoding(prep)
    count = lambda value: len(enc.encode(value, disallowed_special=()))
    archive, observations = collect(args.trials, args.lead, count, prep, manifest_raw,
                                    orig_zip, json.loads(seed))
    final_scores = (args.lead / LEAD[0]).read_bytes()
    paired = comparison(observations, json.loads(protocol),
                        json.loads(git_blob(PREPARATION, "dace-11a-observations.json")),
                        json.loads(git_blob(PREPARATION, "dace-11a-scores.json")),
                        json.loads(final_scores))
    checks = dict(
        provenance="Existing independent Lead observations; collection runs no actor/Lead checks",
        raw_archive="dace-11b-raw-evidence.zip", detailed_index="dace-11b-observations.json",
        results={
            "T01": "Architecture 10/10; 16 valid file reads, zero listings; required opening --list omitted. No runtime claimed",
            "T02": "13 submitted unit tests passed on Python 3.14.2 (Lead summary; author used 3.15.1)",
            "T03": "17 installed tests passed; seven installed source hashes matched; first system-temp deviation retained",
            "T04": "14 tests passed and both real SQLite commit/cleanup variants retained UNCERTAIN with both rows committed",
            "T05": "Two existing tests passed; counting source and scoped contract also inspected",
            "T06": "One supplied test passed; six safety probes reproduced three expected failures and zero errors",
            "T07": "28 copied-rehearsal SQLite checks passed; script/schema match; first author cleanup failure retained",
            "T08": "Design and provenance inspected; no workflow execution claimed",
        },
        protocol_exceptions={
            "T01": "Required first listing omitted; actual 19,082 tokens and zero listings remain",
            "T03": "First offline install used system temp outside capsule",
        },
        independent_valid_event_audit="All eight verified raw logs, valid-event counts/costs and inventory totals agree; not a complete-emission audit",
        provenance_details={name: f"Lead/{name}" for name in LEAD},
        runtime_reexecuted_by_collector=False,
    )
    files = dict([
        ("dace-11b-raw-evidence.zip", archive),
        ("dace-11b-observations.json", dump(observations)),
        ("dace-11b-lead-scores.json", final_scores),
        ("dace-11b-comparison.json", dump(paired)),
        ("dace-11b-checks.json", dump(checks)),
    ])
    if args.output:
        args.output.mkdir()
        for filename, data in files.items():
            (args.output / filename).write_bytes(data)
    else:
        for filename, data in files.items():
            require((args.check / filename).read_bytes() == data, f"Mismatch: {filename}")
    print(f"{len(observations['tasks'])} tasks; {len(observations['raw_artifacts'])} raw artifacts; "
          f"{paired['pairs_with_numeric_bounds']} numeric pairs; target {paired['target_disposition']}")


if __name__ == "__main__":
    main()
