import sys, json, hashlib, difflib, os, subprocess
from pathlib import Path
sys.stdout.reconfigure(encoding='utf8', errors='replace')
OUT = Path(__file__).resolve().parent
GUIDE = Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f')
TRIALS = Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-trials-mus7l6zj')
def inventory(root):
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts and '.git' not in p.parts}
def log_read(p):
    with (OUT/'parsed_reads.jsonl').open('a',encoding='utf8') as f:
        f.write(json.dumps({'path':str(p), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest(), 'mode':'programmatic parse, selected fields printed; not full manual read'})+'\n')
if sys.argv[1] == 'brief':
    for tid in sys.argv[2:]:
        p=TRIALS/tid/'trial-result.json'; obj=json.loads(p.read_text(encoding='utf-8-sig'));log_read(p)
        print('TRIAL',tid,'KEYS',list(obj))
        for k in ['status','findings','findings_ambiguities','ambiguities','unnecessary_escalations','limitations','criterion_results','summary_results','gaps']:
            if k in obj: print(k,json.dumps(obj[k],ensure_ascii=False))
        print('COMMANDS',json.dumps([{'command':c.get('argv',c.get('command')), 'exit_code':c.get('exit_code'), 'label':c.get('label'), 'stdout_tail':str(c.get('stdout',''))[-350:], 'stderr_tail':str(c.get('stderr',''))[-350:]} for c in obj.get('commands',[])],ensure_ascii=False))
elif sys.argv[1] == 'summary':
    for tid in sys.argv[2:]:
        p=TRIALS/tid/'trial-result.json'; obj=json.loads(p.read_text(encoding='utf-8-sig'));log_read(p)
        print('TRIAL',tid,'KEYS',list(obj))
        for k,v in obj.items():
            if k not in ('read_paths','reads','files_read','input_files','commands','files_actually_read','applicability_decisions','guide_reads','actual_reads'):
                print(k, json.dumps(v,ensure_ascii=False)[:7500])
        if 'commands' in obj:
            print('COMMAND SUMMARY',json.dumps([{k:v for k,v in c.items() if k not in ('stdout','stderr','output','command_text')} for c in obj['commands']],ensure_ascii=False)[:12000])
elif sys.argv[1] == 'delta':
    a=TRIALS/'T01'/'spec';b=GUIDE/'spec';ia=inventory(a);ib=inventory(b)
    changes=[k for k in sorted(ia.keys()|ib.keys()) if ia.get(k)!=ib.get(k)]
    (OUT/'old-new-file-delta.json').write_text(json.dumps({'old':str(a),'new':str(b),'changed':changes},indent=2),encoding='utf8')
    print('CHANGED',json.dumps(changes,indent=2))
    for k in changes:
        if k.endswith('.md') and (a/k).exists() and (b/k).exists():
            log_read(a/k);log_read(b/k)
            print(''.join(difflib.unified_diff((a/k).read_text(encoding='utf8').splitlines(True),(b/k).read_text(encoding='utf8').splitlines(True),fromfile='old/'+k,tofile='current/'+k)))
elif sys.argv[1] == 'inventory':
    roots={'guide':GUIDE, **{tid:TRIALS/tid for tid in sys.argv[2:]}}
    data={k:inventory(r) for k,r in roots.items()}
    (OUT/'input-inventory-before.json').write_text(json.dumps(data,indent=2),encoding='utf8')
    print({k:len(v) for k,v in data.items()})
elif sys.argv[1] == 'facts':
    old=TRIALS/'T01'/'spec';current=GUIDE/'spec'
    old_m=json.loads((old/'snapshot-manifest.json').read_text());cur_m=json.loads((current/'snapshot-manifest.json').read_text())
    old_p=json.loads((old/'profiles/core.json').read_text());cur_p=json.loads((current/'profiles/core.json').read_text())
    ia,ib=inventory(old),inventory(current)
    changes=[k for k in sorted(ia.keys()|ib.keys()) if ia.get(k)!=ib.get(k)]
    roots={tid:inventory(TRIALS/tid/'spec') for tid in ['T01','T02','T03','T04','T05','T06']}
    findings={'old_commit':old_m['source_commit'],'current_commit':cur_m['source_commit'],'old_profile_lifecycle':old_p['lifecycle'],'current_profile_lifecycle':cur_p['lifecycle'],'current_collection_version':cur_p['collection_version'],'requirements_equal':old_p['requirements']==cur_p['requirements'],'requirements_count':len(cur_p['requirements']),'old_spec_file_count':len(ia),'current_spec_file_count':len(ib),'changed_spec_paths':changes,'old_trial_spec_inventory_equal':{tid:x==ia for tid,x in roots.items()},'changed_areas':sorted(set(k.split('/')[3] for k in changes if k.startswith('docs/Authoritative/Canon/')))}
    (OUT/'comparison-facts.json').write_text(json.dumps(findings,indent=2),encoding='utf8')
    print(json.dumps(findings,indent=2))
    diff=''.join(''.join(difflib.unified_diff((old/k).read_text(encoding='utf8').splitlines(True),(current/k).read_text(encoding='utf8').splitlines(True),fromfile='old/'+k,tofile='current/'+k)) for k in changes if k.endswith(('.py','.md','.json')) and (old/k).exists() and (current/k).exists())
    (OUT/'old-new.diff').write_text(diff,encoding='utf8')
elif sys.argv[1]=='integrity':
    before=json.loads((OUT/'input-inventory-before.json').read_text())
    roots={'guide':GUIDE, **{tid:TRIALS/tid for tid in before if tid!='guide'}}
    now={k:inventory(r) for k,r in roots.items()}
    differences={k:{'added':sorted(now[k].keys()-v.keys()),'removed':sorted(v.keys()-now[k].keys()),'modified':sorted(p for p in v.keys()&now[k].keys() if v[p]!=now[k][p])} for k,v in before.items()}
    (OUT/'input-integrity-after.json').write_text(json.dumps(differences,indent=2),encoding='utf8')
    print(json.dumps(differences,indent=2))
