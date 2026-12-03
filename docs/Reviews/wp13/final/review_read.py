import sys, json, hashlib
from pathlib import Path
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
ROOTS = {
    'guide': Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f'),
    'trials': Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-trials-mus7l6zj'),
}
root = ROOTS[sys.argv[1]].resolve()
body = '--body' in sys.argv
for value in (x for x in sys.argv[2:] if x != '--body'):
    rel, sep, span = value.partition(':')
    path = (root / rel).resolve()
    if not path.is_relative_to(root):
        raise RuntimeError('outside approved review input')
    data = path.read_bytes()
    lines = data.decode('utf-8-sig').splitlines()
    start, end = 1, len(lines)
    if sep:
        parts = span.split('-')
        start = int(parts[0]); end = int(parts[-1])
    if body and lines and lines[0] == '---':
        front_end = lines[1:].index('---') + 2
        start = max(start, front_end + 1)
    record = {'utc': datetime.now(timezone.utc).isoformat(), 'path': str(path), 'requested_start':start, 'requested_end':end, 'sha256':hashlib.sha256(data).hexdigest(), 'note':'Requested output range; tool truncation/failures must be considered separately.'}
    with (OUT / 'reads.jsonl').open('a', encoding='utf8') as log:
        log.write(json.dumps(record) + '\n')
    print(f'FILE {path} [{start}-{end}]')
    for n in range(start, min(end, len(lines)) + 1):
        print(f'{n:4}: {lines[n-1]}')
