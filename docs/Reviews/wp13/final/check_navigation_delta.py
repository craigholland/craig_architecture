from pathlib import Path
import json, hashlib, difflib, re
OUT=Path(__file__).resolve().parent
source=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-review-delta/navigation-scope-delta.json')
base=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f/spec')
obj=json.loads(source.read_text(encoding='utf8'))
assert obj['base_revision']=='38b4d6f555ea1df6eca313af0f7f52a126de3f2c'
assert [f['path'] for f in obj['files']]==['README.md','docs/README.md']
results=[]
for f in obj['files']:
    old,new=f['old_text'],f['new_text']
    assert hashlib.sha256(old.encode()).hexdigest()==f['old_sha256']
    assert hashlib.sha256(new.encode()).hexdigest()==f['new_sha256']
    assert (base/f['path']).read_bytes()==old.encode()
    def pieces(text):
        before,body=text.split('## Scope\n\n',1)
        scope,after=body.split('\n## Binding Decisions',1)
        return before,scope,after
    ob,os,oa=pieces(old);nb,ns,na=pieces(new)
    assert (ob,oa)==(nb,na), 'change outside scope'
    old_links=re.findall(r'\[[^\]]+\]\(([^)]+)\)',old)
    new_links=re.findall(r'\[[^\]]+\]\(([^)]+)\)',new)
    start=len(nb.splitlines())+3;end=start+len(ns.splitlines())-1
    result={k:f[k] for k in ['path','old_sha256','new_sha256']}
    result.update(old_matches_supplied38b=True,only_scope_changed=True,metadata_rules_unchanged=True,link_occurrences_equal=old_links==new_links,link_target_set_equal=set(old_links)==set(new_links),removed_link_occurrences=[x for x in old_links if x not in new_links],added_link_occurrences=[x for x in new_links if x not in old_links],new_scope_lines=[start,end],new_scope=ns)
    results.append(result)
    print(f['path'],start,end)
    print(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='old/'+f['path'],tofile='new/'+f['path'])))
(OUT/'navigation-delta-check.json').write_text(json.dumps({'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'results':results},indent=2),encoding='utf8')
print('PASS: exact old/new digests, old38b match, only Scope changed; other metadata/rules unchanged')
print('Link comparisons:',json.dumps([{k:r[k] for k in ['path','link_occurrences_equal','link_target_set_equal','removed_link_occurrences','added_link_occurrences']} for r in results]))
