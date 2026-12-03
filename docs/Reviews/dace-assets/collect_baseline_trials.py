"""Collect DACE-11A artifacts and visible-read estimates without changing actors' work."""
from __future__ import annotations
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tiktoken

HERE = Path(__file__).resolve().parent
SKIP = {".venv", "venv", "__pycache__", "build", "dist", ".git", ".pytest_cache"}
# 1-based helper events. These are evidence dispositions, not edits to actors' logs.
# T02 evidence reports oversized manifest output and a failed cp1252 read.
# T06 evidence reports the same cp1252 failure, followed by a successful UTF-8 read.
UNCERTAIN = {"T02": {16: "Manifest output truncated; only corrected header read relied on", 18: "UnicodeEncodeError, no confirmed document emission"},
             "T06": {8: "UnicodeEncodeError; successful retry is event 12"},
             "T08": {7: "UnicodeEncodeError; successful retry is event 9"}}

def sha(raw): return hashlib.sha256(raw).hexdigest()

def main():
    fixture_raw = (HERE / "dace-11a-fixtures.json").read_bytes()
    fixtures = json.loads(fixture_raw)
    encoding = tiktoken.get_encoding("o200k_base")
    def count(value): return len(encoding.encode(value, disallowed_special=()))
    results = []
    for fixture in fixtures["tasks"]:
        capsule = Path(fixture["capsule"])
        evidence = capsule / "output/evidence.json"
        if not evidence.exists():
            results.append(dict(id=fixture["id"], status="not_collected_no_evidence")); continue
        initial = {row["path"]:row for row in fixture["files"]}
        original_intact = all(sha((capsule/path).read_bytes())==row["sha256"] for path,row in initial.items()
                              if path.startswith("guide/") or path in ("read_guide.py", "TASK.md"))
        destination = HERE / "dace-11a-trials" / fixture["id"]
        destination.mkdir(parents=True,exist_ok=True)
        copies = []
        for p in sorted(capsule.rglob("*")):
            relative = p.relative_to(capsule)
            if not p.is_file() or relative.parts[0] == "guide": continue
            if any(x in SKIP or x.endswith(".egg-info") or x.endswith(".dist-info") for x in relative.parts): continue
            target = destination / relative
            # Raw trial Markdown is an observation, not a newly authoritative repo document.
            if target.suffix == ".md": target=target.with_suffix(".md.txt")
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(p,target)
            copies.append(dict(original_path=relative.as_posix(),retained_path=target.relative_to(HERE).as_posix(),
                               bytes=p.stat().st_size,sha256=sha(p.read_bytes())))
        reads=[]; parse_errors=[]
        for line_number,line in enumerate((capsule/"reads.jsonl").read_text().splitlines(),1):
            if not line.strip(): continue
            try: reads.append(json.loads(line))
            except json.JSONDecodeError:
                parse_errors.append(dict(line=line_number,raw_fragment=line))
        reconstructed=[]
        if parse_errors:
            # Do not repair raw logs. T07's captured tool result independently supplies this read.
            assert fixture["id"]=="T07" and len(parse_errors)==1
            assert parse_errors[0]["raw_fragment"]=='kens": 1289, "text_bytes": 7113}'
            path="docs/Authoritative/Canon/Persistence/record-identity-standard.md"
            assert not any(r["path"]==path for r in reads)
            actor=json.loads(evidence.read_text())
            command=next(c for c in actor["commands"] if c.get("command","").endswith("read_guide.py "+path))
            assert command["result"]["exit_code"]==0 and "truncated" not in command["result"]["output"].lower()
            raw=(capsule/"guide"/path).read_bytes()
            text=raw.decode("utf-8-sig").replace("\r\n","\n")
            assert count(text)==1289
            recovered=dict(utc=None,path=path,start=1,end=None,source_sha256=sha(raw),text_sha256=sha(text.encode()),
                           text_tokens=count(text),text_bytes=len(text.encode()),
                           provenance="Reconstructed from successful untruncated captured actor command and immutable input; damaged raw log retained. Timestamp and concurrent event order unknown.")
            reads.insert(5,recovered)
            reconstructed.append(recovered)
        excluded = UNCERTAIN.get(fixture["id"], {})
        unions = defaultdict(set)
        list_tokens = 0
        for read in reads:
            if read["path"] == "<file-list>": list_tokens = read["text_tokens"]; continue
            raw = (capsule/"guide"/read["path"]).read_bytes()
            assert sha(raw)==read["source_sha256"]
            lines=raw.decode("utf-8-sig").replace("\r\n","\n").splitlines(keepends=True)
            chosen="".join(lines[read["start"]-1:read["end"]])
            assert sha(chosen.encode())==read["text_sha256"]
            assert count(chosen)==read["text_tokens"]
            unions[read["path"]].update(range(read["start"]-1, min(read["end"] or len(lines),len(lines))))
        unique=0
        for path,numbers in unions.items():
            lines=(capsule/"guide"/path).read_text(encoding="utf-8-sig").replace("\r\n","\n").splitlines(keepends=True)
            unique += count("".join(lines[n] for n in sorted(numbers)))
        inputs=[]
        for path,row in initial.items():
            if path=="TASK.md" or path.startswith("project/"):
                # Retain original bytes from the prepared fixture; do not count an actor's later edits as input.
                original = None
                p=capsule/path
                if p.exists() and sha(p.read_bytes())==row["sha256"]: original=p.read_bytes()
                # Frozen protocol/preparation reconstructs modified fixtures; only T05 is expected to add a contract.
                if original is None: raise AssertionError("Initial fixture mutated without preserved original: "+path)
                inputs.append(dict(path=path,sha256=row["sha256"],tokens=count(original.decode("utf-8-sig").replace("\r\n","\n"))))
        results.append(dict(id=fixture["id"],status="collected",source_guide_and_operator_inputs_intact=original_intact,
                            raw_log_parse_errors=parse_errors,reconstructed_events=reconstructed,
                            documentation=dict(unique_attempted_file_tokens=unique,unique_listing_tokens=list_tokens,
                                cumulative_attempted_tokens=sum(r["text_tokens"] for r in reads),logged_reads_including_lists=len(reads),
                                unique_files=len(unions),first_log_utc=reads[0]["utc"],last_log_utc=reads[-1]["utc"],
                                confirmed_emission_cumulative_lower_bound=sum(r["text_tokens"] for i,r in enumerate(reads,1) if i not in excluded),
                                excluded_or_uncertain_events=[dict(event=i,reason=reason,logged_tokens=reads[i-1]["text_tokens"]) for i,reason in excluded.items()],
                                limitation="Helper logs before stdout emission. Encoding failures may log unread text. Attempted totals are upper estimates; inspect actor command evidence and report confirmed-read lower bounds separately. These are literal-text tokens, not provider usage or complete elapsed time."),
                            local_input_tokens=inputs,artifacts=copies))
        assert original_intact
    result=dict(artifact_schema="dace-11a-observations-v1",governing_document="../dace-11a-baseline-trials.md",
                protocol_sha256=fixtures["protocol_sha256"],fixture_manifest_sha256=sha(fixture_raw),
                python=sys.version,encoding="o200k_base",tasks=results,
                collection_limits="Actor artifacts are copied byte-exact with Markdown stored as .md.txt to preserve observation rather than classify it as guide content. Generated environments/caches/install metadata omitted. Source/runtime/tool authorization unchanged. Raw actor claims require lead review; none are automatically accepted scores.")
    (HERE/"dace-11a-observations.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps([dict(id=x["id"],status=x["status"],documentation=x.get("documentation")) for x in results],indent=2))

if __name__ == "__main__": main()
