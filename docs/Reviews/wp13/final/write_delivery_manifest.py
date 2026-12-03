from pathlib import Path
import json,hashlib
OUT=Path(__file__).resolve().parent
rows=[]
for p in sorted(OUT.iterdir()):
    if p.is_file() and p.name!='delivery-manifest.json':
        rows.append({'path':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
commands=[json.loads(line) for line in (OUT/'commands.jsonl').read_text(encoding='utf8').splitlines()]
unexpected=[r['label'] for r in commands if r['exit_code']!=r['expected_exit_code']]
assert not unexpected
data={'scope':'top-level reviewer-authored reports, logs, scripts and derived evidence only','files':rows,'manifest_excludes_itself':True,'excluded_subtrees':['scratch/'],'exclusion_reason':'Generated test, migration and ontology-validation scratch is not deliverable evidence. No copied guide/test tree is included.','independent_command_count':len(commands),'unexpected_independent_command_results':unexpected,'input_guide_and_original_trials_changed':False,'main_report':'review.md','completed_bounded_supplement':'supplement.md'}
(OUT/'delivery-manifest.json').write_text(json.dumps(data,indent=2),encoding='utf8')
print('Ready:',len(rows),'top-level files;',len(commands),'substantive command records; scratch/ excluded; unexpected results:',unexpected)
