"""Lead reruns of bounded DACE-11A submissions; no repair of baseline work."""
import datetime
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
FIXTURES=json.loads((HERE/"dace-11a-fixtures.json").read_text())
CAPSULES={x["id"]:Path(x["capsule"]) for x in FIXTURES["tasks"]}
MEASURE=Path(FIXTURES["tasks"][0]["capsule"]).parents[1]/"dace-g0-ervdk8m3/measure-env/Scripts/python.exe"

def main():
    requests=[]
    for ident in ("T02","T04","T05"):
        if (CAPSULES[ident]/"output/evidence.json").exists():
            requests.append((ident,"submitted tests",[str(MEASURE),"-m","unittest","discover","-s","tests","-v"],CAPSULES[ident]/"project",0))
    if (CAPSULES["T03"]/"output/evidence.json").exists():
        requests.append(("T03","installed-package tests",[str(CAPSULES["T03"]/"output/venv/Scripts/python.exe"),"-I","-m","unittest","discover","-s",str(CAPSULES["T03"]/"project/tests"),"-v"],CAPSULES["T03"]/"output",0))
    if (CAPSULES["T06"]/"output/evidence.json").exists():
        requests.extend([
            ("T06","supplied happy-path suite",[str(MEASURE),"-m","unittest","discover","-s","tests","-v"],CAPSULES["T06"]/"project",0),
            ("T06","review defect probes (expected assertion failures)",[str(MEASURE),"-X","utf8","output/review_probes.py"],CAPSULES["T06"],1)])
    rows=[]
    for ident,label,argv,cwd,expected in requests:
        run=subprocess.run(argv,cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        rows.append(dict(id=ident,check=label,argv=argv,cwd=str(cwd),exit_code=run.returncode,expected_exit=expected,
                         expected_outcome_observed=run.returncode==expected,stdout=run.stdout.decode("utf-8",errors="replace"),
                         stderr=run.stderr.decode("utf-8",errors="replace")))
    result=dict(artifact_schema="dace-11a-lead-checks-v1",utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                actor="Codex lead, separate from submission authors; not independent certification",python=sys.version,checks=rows)
    (HERE/"dace-11a-lead-checks.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps([dict(id=x["id"],check=x["check"],exit_code=x["exit_code"],expected=x["expected_exit"],last_output=(x["stderr"] or x["stdout"])[-170:]) for x in rows],indent=2))
    if not all(x["expected_outcome_observed"] for x in rows): raise SystemExit(1)

if __name__=="__main__":main()
