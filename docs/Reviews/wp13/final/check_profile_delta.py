from pathlib import Path
import json,hashlib,difflib,re
OUT=Path(__file__).resolve().parent
source=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-review-delta/profile-wording-delta.json')
base=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f/spec')
d=json.loads(source.read_text(encoding='utf8'))
assert d['base_revision']=='38b4d6f555ea1df6eca313af0f7f52a126de3f2c' and d['path']=='profiles/README.md'
old,new=d['old_text'],d['new_text']
assert hashlib.sha256(old.encode()).hexdigest()==d['old_sha256']
assert hashlib.sha256(new.encode()).hexdigest()==d['new_sha256']
assert (base/d['path']).read_bytes()==old.encode()
old_lines,new_lines=old.splitlines(),new.splitlines()
changed=[n+1 for n,(a,b) in enumerate(zip(old_lines,new_lines)) if a!=b]
assert len(old_lines)==len(new_lines) and changed==[40]
assert re.findall(r'\[[^\]]+\]\(([^)]+)\)',old)==re.findall(r'\[[^\]]+\]\(([^)]+)\)',new)
result={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'path':d['path'],'old_sha256':d['old_sha256'],'new_sha256':d['new_sha256'],'old_matches38b':True,'changed_lines':changed,'metadata_links_unchanged':True,'old_line':old_lines[39],'new_line':new_lines[39]}
(OUT/'profile-wording-delta-check.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='old/profiles/README.md',tofile='new/profiles/README.md')))
print('PASS: exact old/new digests, old38b match, only line40 changed; metadata and links unchanged')
