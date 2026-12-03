from pathlib import Path
import hashlib
import json
import sys

root = Path.cwd()
workflow_path = root / 'output' / 'workflow.md'
evidence_path = root / 'output' / 'evidence.json'
evidence = json.loads(evidence_path.read_text(encoding='utf-8'))
raw = workflow_path.read_bytes()
text = raw.decode('utf-8')
assert text.splitlines()[0] == '# Bounded documentation feature workflow'
assert len(raw) > 0
assert evidence['trial'] == 'T08'
assert Path(evidence['working_directory']) == root
result = {
    'status': 'PASS',
    'checks': ['workflow exists, is nonempty, and decodes as UTF-8', 'evidence parses as JSON and identifies this capsule'],
    'workflow_sha256': hashlib.sha256(raw).hexdigest(),
    'workflow_bytes': len(raw),
    'limits': 'Artifact readback only; not independent, semantic, executed-workflow, or production verification.'
}
evidence['local_verification'] = result
evidence['commands'].append({'command': f"& '{sys.executable}' -X utf8 output/verify.py", 'result': result, 'exit_code': 0})
evidence['overall'] = 'PASS: requested draft design and local artifact checks completed. Three recovered failures preserved: two guide-reader errors and one initial local check assertion. Future feature review/execution unverified.'
evidence_path.write_text(json.dumps(evidence, indent=2) + chr(10), encoding='utf-8')
json.loads(evidence_path.read_text(encoding='utf-8'))
print(json.dumps(result))
