"""Lead read-only review of the exact DACE-07 PR subject and static arithmetic."""
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
HEAD="058041ed2c307c960e6f69c6ae4bedb99861073e"
BASE="588d7c60d70429e3d11e403100da1e221c585b18"
SOURCE="210a98b3eb50a3675b4005881c3825835dcdc905"

def git(*args):return subprocess.check_output(["git","-C",str(ROOT),*args])
def sha(raw):return hashlib.sha256(raw).hexdigest()

def main():
    paths=git("diff","--name-only",BASE,HEAD).decode().splitlines()
    assert set(paths)=={"docs/Reviews/dace-07-consolidation-analysis.md","docs/Reviews/dace-assets/dace-07-analysis.json"}
    analysis=json.loads(git("show",HEAD+":docs/Reviews/dace-assets/dace-07-analysis.json"))
    baseline_raw=git("show",HEAD+":docs/Reviews/dace-assets/baseline.json")
    baseline=json.loads(baseline_raw)
    baseline_hash=dict(reported=analysis["source_baseline_sha256"],git_raw_sha256=sha(baseline_raw),
                       git_blob=git("rev-parse",HEAD+":docs/Reviews/dace-assets/baseline.json").decode().strip(),
                       matches_git_raw=analysis["source_baseline_sha256"]==sha(baseline_raw),
                       matches_crlf_checkout=analysis["source_baseline_sha256"]==sha(baseline_raw.replace(b"\n",b"\r\n")))
    assert baseline_hash["matches_git_raw"] or baseline_hash["matches_crlf_checkout"]
    assert analysis["source_revision"]==SOURCE and analysis["analysis_base"]==BASE
    spec=importlib.util.spec_from_file_location("dace_measure",HERE/"measure_inventory.py")
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    groups=baseline["duplicated_prose"]["groups_detail"]
    assert len(groups)==len(analysis["duplicate_groups"])==41
    checked=0
    for i,(original,reported) in enumerate(zip(groups,analysis["duplicate_groups"]),1):
        assert reported["baseline_ordinal"]==i and reported["group_id"]==f"D{i:02}"
        assert reported["normalized_prose_sha256"]==sha(original["text"].encode())
        assert [(x["path"],x["body_line"]) for x in reported["occurrences"]]==[(x["path"],x["body_line"]) for x in original["occurrences"]]
        for occurrence in reported["occurrences"]:
            text=git("show",SOURCE+":"+occurrence["path"]).decode("utf-8-sig").replace("\r\n","\n")
            match=re.match(r"\A---\n(.*?)\n---(?:\n|$)",text,re.S)
            body=text[match.end():] if match else text
            offset=len(text[:match.end()].splitlines()) if match else 0
            assert occurrence["git_blob_line"]==offset+occurrence["body_line"]
            actual=dict((line,value) for value,line in module.paragraphs(body))
            assert actual[occurrence["body_line"]]==original["text"]
            checked+=1
    assert checked==219
    routes=[]
    for task,reported in zip(baseline["tasks"],analysis["static_routes"]):
        assert task["id"]==reported["id"]
        assert task["essential"]==reported["essential_paths"] and task["conditional"]==reported["conditional_paths"]
        assert task["essential_counts"]["tokens"]==reported["essential_static_tokens"]
        assert task["with_all_listed_conditions_counts"]["tokens"]==reported["all_listed_static_tokens"]
        def cost(selected):
            return sum(max(0,sum(x["path"] in set(selected) for x in g["occurrences"])-1)*g["tokens_per_occurrence"] for g in groups)
        essential=cost(task["essential"]);combined=cost(task["essential"]+task["conditional"])
        assert essential==reported["essential_repeat_upper_bound"] and combined==reported["all_listed_repeat_upper_bound"]
        routes.append(dict(id=task["id"],essential_repeat_upper_bound=essential,all_listed_repeat_upper_bound=combined))
    archive=Path(tempfile.mkdtemp(prefix="dace-pr21-review-"))
    with tarfile.open(fileobj=io.BytesIO(git("archive",HEAD))) as tar:tar.extractall(archive,filter="data")
    python=str(ROOT/".venv/Scripts/python.exe")
    commands=[
        [python,"-B","tools/docs.py","check"],
        [python,"-B","tools/docs.py","sources"],
        [python,"-B","tools/check_examples.py"],
        [python,"-B","tools/adoption.py","check"],
        [python,"-B","-m","unittest","discover","-s","tools","-p","test_*.py"],
    ]
    results=[]
    for argv in commands:
        run=subprocess.run(argv,cwd=archive,capture_output=True)
        results.append(dict(argv=argv,cwd=str(archive),exit_code=run.returncode,stdout=run.stdout.decode(errors="replace"),stderr=run.stderr.decode(errors="replace")))
    whitespace=subprocess.run(["git","-C",str(ROOT),"diff","--check",BASE,HEAD],capture_output=True)
    results.append(dict(argv=["git","diff","--check",BASE,HEAD],cwd=str(ROOT),exit_code=whitespace.returncode,stdout=whitespace.stdout.decode(),stderr=whitespace.stderr.decode()))
    result=dict(artifact_schema="dace-07-lead-review-v1",head=HEAD,base=BASE,source=SOURCE,changed_paths=paths,
                baseline_hash=baseline_hash,verified_duplicate_groups=41,verified_source_occurrences=checked,verified_static_routes=routes,
                clean_read_only_git_archive=str(archive),checks=results,
                limits="Independent from Dot author, same host. Analysis/source arithmetic and repository checks, not revised-guide trials, fixture execution, architectural approval or merge.")
    (HERE/"dace-07-lead-review.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({k:v for k,v in result.items() if k!="checks"},indent=2))
    print(json.dumps([dict(command=x["argv"],exit_code=x["exit_code"],tail=(x["stdout"]+x["stderr"])[-200:]) for x in results],indent=2))
    assert all(x["exit_code"]==0 for x in results)

if __name__=="__main__":main()
