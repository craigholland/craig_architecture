import os, sys, json, subprocess, time
from pathlib import Path
OUT=Path(__file__).resolve().parent
GUIDE=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f')
TRIALS=Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-trials-mus7l6zj')
PYTHON='K:/keven/codex_repo/craig_architecture/.venv/Scripts/python.exe'
scratch=OUT/'scratch';scratch.mkdir(exist_ok=True)
env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8',TMP=str(scratch),TEMP=str(scratch),TMPDIR=str(scratch))
sys.stdout.reconfigure(encoding='utf8', errors='replace')
def run(label,root,args,expected=0):
    argv=[PYTHON,'-B',*args];started=time.time()
    p=subprocess.run(argv,cwd=root,env=env,capture_output=True,text=True,encoding='utf8',errors='replace',timeout=90)
    r=dict(label=label,argv=argv,cwd=str(root),exit_code=p.returncode,expected_exit_code=expected,stdout=p.stdout,stderr=p.stderr,seconds=time.time()-started,environment_overrides={k:env[k] for k in ['PYTHONDONTWRITEBYTECODE','PYTHONIOENCODING','TMP','TEMP','TMPDIR']})
    with (OUT/'commands.jsonl').open('a',encoding='utf8') as f:f.write(json.dumps(r)+'\n')
    print(label, 'exit',p.returncode,'expected',expected, (p.stdout+p.stderr)[-450:].strip())
    return r
if sys.argv[1]=='base':
    run('current-guide-docs',GUIDE,['spec/tools/docs.py','check','--root','spec'])
    run('current-guide-evidence-example',GUIDE,['spec/tools/check_examples.py','--root','spec'])
    run('current-guide-profile',GUIDE,['spec/tools/adoption.py','check','--root','spec'])
    run('current-guide-snapshot',GUIDE,['spec/tools/adoption.py','verify','--snapshot','spec'])
    run('current-count-behavior',GUIDE,['-m','unittest','discover','-s','tests','-v'])
    for tid in ['T01','T02','T03','T04','T05','T06']:
        run(tid+'-behavior',TRIALS/tid,['-m','unittest','discover','-s','tests','-v'])
        run(tid+'-snapshot',TRIALS/tid,['spec/tools/adoption.py','verify','--snapshot','spec'])
    run('T01-local-binding',TRIALS/'T01',['check_project.py'])
    run('T05-source-check',TRIALS/'T05',['tools/check_source_io.py'])
    run('T05-deliberate-strict-contract-failure',TRIALS/'T05',['tools/check_legacy_contract.py'],expected=1)
elif sys.argv[1]=='profile-negative':
    code="""import sys,unittest
sys.path.insert(0,'C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f/spec/tools')
import test_adoption
names=[n for n in unittest.defaultTestLoader.getTestCaseNames(test_adoption.AdoptionChecks) if n not in ('test_export_reads_real_commit_and_copies_exact_bytes','test_excluded_dependency_fails_before_destination_created')]
print('Selected tests:',names)
result=unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(test_adoption.AdoptionChecks(n) for n in names))
raise SystemExit(not result.wasSuccessful())
"""
    run('current-profile-and-snapshot-negative-regressions',OUT,['-c',code])
elif sys.argv[1]=='fixture':
    code="""import sys,unittest,pathlib,runpy
base=pathlib.Path('C:/Users/craig/AppData/Local/Temp/craig-wp13-approved-38b4d6f/spec/examples/python')
sys.path.insert(0,str(base/'src'))
suite=unittest.defaultTestLoader.discover(str(base/'tests'))
result=unittest.TextTestRunner(verbosity=2).run(suite)
import guide_fixture
assert pathlib.Path(guide_fixture.__file__).is_relative_to(base)
print('Fixture imported from:',guide_fixture.__file__)
if not result.wasSuccessful(): raise SystemExit(1)
runpy.run_path(str(base/'migration_demo.py'),run_name='__main__')
"""
    run('current-python-orm-fixture',OUT,['-c',code])
elif sys.argv[1]=='followup':
    for tid in sys.argv[2:]:
        assert tid in ('T01R','T06R')
        run(tid+'-behavior-independent',TRIALS/tid,['-m','unittest','discover','-s','tests','-v'])
        run(tid+'-docs-independent',TRIALS/tid,['spec/tools/docs.py','check','--root','spec'])
        run(tid+'-profile-independent',TRIALS/tid,['spec/tools/adoption.py','check','--root','spec'])
        run(tid+'-snapshot-independent',TRIALS/tid,['spec/tools/adoption.py','verify','--snapshot','spec'])
        run(tid+'-evidence-example-independent',TRIALS/tid,['spec/tools/check_examples.py','--root','spec'])
elif sys.argv[1]=='t06r-audit':
    run('T06R-native-five-negative-bindings-and-preservation-independent',TRIALS/'T06R',['evidence/trial_checks.py'])
elif sys.argv[1]=='deltas':
    run('navigation-scope-editorial-delta-independent',OUT,[str(OUT/'check_navigation_delta.py')])
    run('profile-wording-editorial-delta-independent',OUT,[str(OUT/'check_profile_delta.py')])
elif sys.argv[1]=='report-ontology':
    run('independent-review-report-ontology',OUT,[str(OUT/'validate_reports.py')])
