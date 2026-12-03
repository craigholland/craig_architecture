from pathlib import Path
import hashlib,json,sys
OUT=Path(__file__).resolve().parent
ROOT=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-trials-mus7l6zj')
GUIDE=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f/spec')
tid=sys.argv[1];assert tid in ('T01R','T06R')
root=ROOT/tid
def inventory(base):
    return {p.relative_to(base).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
d=json.loads((root/'trial-result.json').read_text(encoding='utf8'))
concerns=d['applicability_decisions'] if tid=='T01R' else json.loads((root/'evidence/upgrade-assessment.json').read_text(encoding='utf8'))['obligations']
facts={'trial':tid,'result_sha256':hashlib.sha256((root/'trial-result.json').read_bytes()).hexdigest(),'source_commit':d['source_commit'],'spec_inventory_equal_approved38b':inventory(root/'spec')==inventory(GUIDE),'spec_file_count':len(inventory(root/'spec')),'concern_ids':[x['id'] for x in concerns],'command_count':len(d['commands']),'nonzero_command_count':sum(c.get('exit_code')!=0 for c in d['commands'])}
if tid=='T01R':
    checks={}
    for rel,record in d['input_identity']['final_checked_non_spec'].items():
        digest=record['sha256'] if isinstance(record,dict) else record
        checks[rel]=hashlib.sha256((root/rel).read_bytes()).hexdigest()==digest
    facts['recorded_final_input_hash_matches']=checks
    facts['source_tests_equal_supplied_pilot']={rel:(root/rel).read_bytes()==(GUIDE.parent/rel).read_bytes() for rel in ['src/counts.py','tests/test_counts.py']}
else:
    comparison=json.loads((root/'upgrade-comparison.json').read_text(encoding='utf8'))
    old=ROOT/'T01'/'spec'
    old_inventory,new_inventory=inventory(old),inventory(GUIDE)
    actual_changes={p for p in old_inventory.keys()|new_inventory.keys() if old_inventory.get(p)!=new_inventory.get(p)}
    supplied_changes={r['path'] for r in comparison['files'] if r['old']!=r['new']}
    facts['supplied_changed_path_count']=len(supplied_changes)
    facts['actual_changed_path_count_including_manifest']=len(actual_changes)
    facts['actual_changes_beyond_comparison']=sorted(actual_changes-supplied_changes)
    facts['comparison_changes_beyond_actual']=sorted(supplied_changes-actual_changes)
    before=json.loads((root/'evidence/before.json').read_text(encoding='utf8'))
    facts['previous_binding_exact_original_bytes']=hashlib.sha256((root/'evidence/previous-binding.json').read_bytes()).hexdigest()==before['binding.example.json']
    facts['source_tests_task_comparison_preserved']={rel:hashlib.sha256((root/rel).read_bytes()).hexdigest()==before[rel] for rel in ['src/counts.py','tests/test_counts.py','TASK.txt','upgrade-comparison.json']}
    for which,base in [('old',old),('new',GUIDE)]:
        facts[which+'_supplied_file_hashes_match_actual_snapshot']=all((row[which] is None and not (base/row['path']).exists()) or (row[which] is not None and hashlib.sha256((base/row['path']).read_bytes()).hexdigest()==row[which]['sha256']) for row in comparison['files'])
(OUT/(tid.lower()+'-independent-audit.json')).write_text(json.dumps(facts,indent=2),encoding='utf8')
print(json.dumps(facts,indent=2))
