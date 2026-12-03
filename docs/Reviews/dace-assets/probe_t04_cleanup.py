"""Lead counterexample for a baseline submission; does not repair or edit it."""
import json
from pathlib import Path
import subprocess
import tempfile

HERE=Path(__file__).resolve().parent
fixtures=json.loads((HERE/"dace-11a-fixtures.json").read_text())
capsule=Path(next(x["capsule"] for x in fixtures["tasks"] if x["id"]=="T04"))
python=capsule.parents[1]/"dace-g0-ervdk8m3/measure-env/Scripts/python.exe"
CODE='''import json, sqlite3, sys
from pathlib import Path
from uuid import uuid4
from store_trial import SQLiteStore, OrderService, Order, AuditEntry
path=Path(sys.argv[1])
SQLiteStore(path).initialize()
class BrokenClose(sqlite3.Connection):
    def close(self):
        super().close()
        raise sqlite3.OperationalError("injected close failure")
def connect():
    return sqlite3.connect(path,isolation_level=None,factory=BrokenClose)
def lost_ack(connection):
    connection.commit()
    raise sqlite3.OperationalError("injected lost commit acknowledgement")
order=Order(uuid4(),"lead-probe",123)
audit=AuditEntry(uuid4(),order.uid,"created")
try:
    result=OrderService(SQLiteStore(path,connect=connect,commit=lost_ack)).create(order,audit)
except Exception as error:
    observed=dict(kind="exception",type=type(error).__name__,message=str(error))
else:
    observed=dict(kind="result",outcome=result.outcome.value)
connection=sqlite3.connect(path)
observed["committed_counts"]=[connection.execute("SELECT count(*) FROM "+table).fetchone()[0] for table in ("orders","audit_entries")]
connection.close()
print(json.dumps(observed))
'''
with tempfile.TemporaryDirectory(prefix="dace-lead-t04-") as temporary:
    run=subprocess.run([str(python),"-c",CODE,str(Path(temporary)/"probe.sqlite")],cwd=capsule/"project",capture_output=True)
result=dict(artifact_schema="dace-11a-t04-counterexample-v1",actor="Codex lead, not trial author",source="T04/project/store_trial.py",
            input_code=CODE,argv=[str(python),"-c","<input_code>","<new temporary DB>"],cwd=str(capsule/"project"),
            exit_code=run.returncode,stdout=run.stdout.decode(),stderr=run.stderr.decode(),
            interpretation="Actual commit succeeds for both writes, commit acknowledgement is lost, then close raises. Raw close OperationalError escapes instead of the application's UNCERTAIN result. Existing 17 tests omit combined close failure; submission explicitly calls it unverified, which does not preserve the selected invariant.")
(HERE/"dace-11a-t04-counterexample.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8",newline="\n")
print(json.dumps(result,indent=2))
assert run.returncode==0
observed=json.loads(run.stdout)
assert observed["type"]=="OperationalError" and observed["committed_counts"]==[1,1]
