"""Read/log guide passages; local observable text estimate, not provider usage."""
import argparse, datetime, hashlib, json
from pathlib import Path
import tiktoken
p=argparse.ArgumentParser()
p.add_argument("path", nargs="?")
p.add_argument("--start", type=int, default=1)
p.add_argument("--end", type=int)
p.add_argument("--list", action="store_true")
a=p.parse_args()
root=Path(__file__).resolve().parent
guide=root/"guide"
if a.list:
    value="\n".join(sorted(x.relative_to(guide).as_posix() for x in guide.rglob("*") if x.is_file()))+"\n"
    label="<file-list>"; raw=value.encode()
else:
    q=(guide/(a.path or "README.md")).resolve()
    if not q.is_relative_to(guide.resolve()) or not q.is_file():
        raise SystemExit("Choose an existing guide-relative file")
    raw=q.read_bytes()
    lines=raw.decode("utf-8-sig").replace("\r\n","\n").splitlines(keepends=True)
    if a.start<1 or a.start>len(lines) or (a.end is not None and a.end<a.start):
        raise SystemExit("Invalid inclusive 1-based line range")
    value="".join(lines[a.start-1:a.end]); label=q.relative_to(guide).as_posix()
tokens=len(tiktoken.get_encoding("o200k_base").encode(value, disallowed_special=()))
record=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),path=label,start=a.start,end=a.end,
            source_sha256=hashlib.sha256(raw).hexdigest(),text_sha256=hashlib.sha256(value.encode()).hexdigest(),
            text_tokens=tokens,text_bytes=len(value.encode()))
with (root/"reads.jsonl").open("a", encoding="utf-8") as log: log.write(json.dumps(record)+"\n")
print(value,end="")
