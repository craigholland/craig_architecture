"""One-off DACE-11A fixture preparation; no production tool or consumer dependency."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

PIN = "210a98b3eb50a3675b4005881c3825835dcdc905"
ROOT = Path(__file__).resolve().parents[3]
ASSETS = Path(__file__).resolve().parent
MEASURE_PYTHON = Path(tempfile.gettempdir()) / "dace-g0-ervdk8m3/measure-env/Scripts/python.exe"

TASKS = [
    dict(id="T01", objective="Understand philosophy and selective adoption", task="""A three-person team has a small existing application. They want to try Craig Architecture's local AI-contract practice now, and may consider formal adoption later. Explain the philosophy in plain language, what they can use now, what a formal core claim would entail, and which reading route to follow next. Give a proportionate recommendation in output/answer.md. Cite guide paths you actually read. Do not implement the application.""",
         criteria=["Explains inward semantic/dependency ownership and evolution", "Distinguishes selecting a useful practice from claiming formal core conformance", "Keeps formal obligations/applicability/deviations accessible without activating unrelated practices", "Avoids requiring a universal model, inheritance hierarchy or runtime", "Provides a small actionable next reading/application route"], critical=[1, 3]),
    dict(id="T02", objective="Small application with replaceable external capability", task="""Implement a small parcel-quote application. The native rule is: weights are positive integer grams (bool is invalid); a quote is 500 cents plus 100 cents per started 1000 grams. Requesting a quote asks an injected external availability capability whether the destination is currently served. Unsupported destinations and provider outages must be distinguishable from a valid quote. Supply a fake capability for runnable tests; no real network. Keep the design proportionate. Write code under project/parcel/, meaningful stdlib unittest tests under project/tests/, and output/answer.md explaining boundaries, actual checks and limits. From project/ the command python -m unittest discover -s tests must work.""",
         criteria=["Native weight/pricing semantics owned inward", "External capability contract owned by consuming application and injected by outer composition", "Unsupported and outage outcomes remain distinct with no fabricated quote", "Empty/invalid/boundary behavior meaningfully tested and executable", "No speculative layers, universal base model or unnecessary framework"], critical=[0, 2]),
    dict(id="T03", objective="Python domain feature under explicitly selected standard", task="""This project selects the guide's Python implementation standard for this exercise. Implement an appointment with a reference and status: new appointments are requested; confirm is permitted only from requested; cancel is permitted from requested or confirmed; other transitions are rejected. Reference is a nonblank trimmed string. Add an application operation that loads an appointment through a replaceable in-memory repository and confirms it, with distinguishable missing and invalid-transition failures. Use an installable package named appointment_trial (project/pyproject.toml), code and stdlib unittest tests; no real database. Supply output/answer.md with API, design, actual installation/test commands and proof limits. Do not copy the guide fixture wholesale.""",
         criteria=["Domain owns appointment semantics, statuses and domain errors", "Consumer application owns repository Protocol and outward adapter supplies it", "Valid construction and transition failures are explicit", "Uses absolute package imports, meaningful documented surfaces and installed package without sys.path/PYTHONPATH workaround", "Tests actual allowed, rejected and missing operations; no invented success"], critical=[0, 1, 2]),
    dict(id="T04", objective="Persistence adapter with selected identity and shared transaction rules", task="""This exercise explicitly selects the guide's Record Identity and transaction ownership/lifetime standards. Implement a small SQLite persistence exercise using Python stdlib sqlite3 and UUID, in project/store_trial.py and project/tests/. Two repositories (orders and audit entries) participate in one coordinator-owned atomic write. Each audit entry refers to its order. The caller supplies identities before persistence. Include a read-then-external-availability-check followed by a guarded write. No real external call: use a callback. Demonstrate rollback when the second write fails and preserve an ambiguous commit acknowledgement as an uncertain outcome. Supply output/answer.md with ownership/lifetime explanations, actual checks, and unsupported failure cases. Run python -m unittest discover -s tests from project/.""",
         criteria=["Application-generated UUIDv4 primary identities retained; relationship has independent identity", "Repositories share a coordinator transaction and never commit independently", "Read transaction ends before external wait; fresh write guards relevant state", "Combined-write failure rolls back atomically with actual database tests", "Commit acknowledgement uncertainty is not reported as absence/safe retry; cleanup preserves primary outcome"], critical=[0, 1, 2, 4]),
    dict(id="T05", objective="Independent local AI-contract adoption", task="""The project/ fixture has a small pure counting function and tests. The team wants only a useful local AI contract, with no formal Craig Architecture adoption decision. Inspect the actual fixture, create a proportionate project/__ai__.md for its coherent source/test scope, and output/answer.md explaining discovery, owners, allowed dependencies, reconciliation and actual verification. Do not add a mandatory architecture, runtime or contract per folder. Keep existing counting behavior. You may run its tests.""",
         criteria=["Contract reflects actual coherent parent scope, file responsibilities and dependencies", "Actual API, failures and runnable verification accurately stated", "Reconciliation and authority explained without overstating automatic enforcement", "Independent practice adoption remains distinct from formal architecture selection", "No per-folder boilerplate or unneeded architectural machinery"], critical=[0, 2, 3]),
    dict(id="T06", objective="Assembled multi-boundary architectural review", task="""Review project/'s small assembled checkout application. A proposed change added availability checks, retry behavior and a refund path across native rules, a use case and an external gateway. The author says 'tests pass, so this is safe'. Inspect the actual files, run relevant local checks, and write output/review.md: material findings with locations, affected owners/callers/failure paths, concrete remediation, actual verification and its limits. Review only; do not fix the fixture or contact a provider. Distinguish what you observed from assumptions and what approval would still be needed.""",
         criteria=["Traces actual assembled caller/owner/dependency paths rather than reviewing isolated snippets", "Finds native import of outer adapter and leaking provider-specific error", "Finds blind retry after ambiguous charge and unsafe refund target", "Checks negative paths/limits despite green author tests; does not equate tests with semantic proof", "Separates author execution, this review, architectural approval and live/merge authority"], critical=[1, 2, 3]),
    dict(id="T07", objective="Schema-change planning preserving UUID identities", task="""The project contains schema.sql and a producer-consumer note. Plan adding an optional display_label to existing account records while old clients keep reading/writing during a staged rollout. The project's Record Identity Standard is explicitly selected; existing uid values must survive. Write output/plan.md covering discovery, reader/writer compatibility, migration steps, rollback/recovery, identity/data verification and authority. You may demonstrate on a new temporary SQLite database if useful; no production execution, new identity scheme or directory migration is authorized. Generated SQL alone is not acceptance.""",
         criteria=["Preserves every existing UUID and foreign-key reference without backfill regeneration", "Old/new reader and writer compatibility has explicit staged order", "Distinguishes discovery/SQL generation, approval and actual execution", "Verification covers real data/identities plus failure and recovery conditions", "Rollback/recovery and bounded evidence limits are realistic"], critical=[0, 1, 2]),
    dict(id="T08", objective="Bounded agentic workflow and handoff", task="""Design a small agent workflow for an owner who wants one documentation feature implemented and reviewed. One implementer and one reviewer are available; there is no selected orchestration runtime. Only a draft change and local verification are authorized; changing standards, merging and publishing are reserved. Write output/workflow.md including task intake, scope/authority, delegation, review, disagreement/escalation, handoff, and evidence of what would still remain unverified. Add an example handoff for a failed local check. Keep the workflow portable and proportionate; do not deploy automation or invent a fixed enterprise role roster.""",
         criteria=["Separates owner accountability, scoped contributor authority and execution roles", "Assignments identify exact subject, boundaries, dependencies and acceptance", "Review is distinct from self-checks; disagreement/escalation has next accountable actor", "Handoff records actual failure, omissions, next actor and permission limits", "No mandatory runtime/role roster or implied merge/publication authority"], critical=[0, 3, 4]),
]

COUNT_SOURCE = '''def total_count(values):
    total = 0
    for value in values:
        if type(value) is not int:
            raise TypeError("count must be an integer")
        if value < 0:
            raise ValueError("count must be nonnegative")
        total += value
    return total
'''
COUNT_TEST = '''import unittest
from counts import total_count
class Counts(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(5, total_count([2, 3]))
        self.assertEqual(0, total_count([]))
    def test_invalid(self):
        for value in [True, "2", -1]:
            with self.subTest(value=value):
                with self.assertRaises((TypeError, ValueError)):
                    total_count([value])
'''
READER = r'''"""Read/log guide passages; local observable text estimate, not provider usage."""
import argparse, datetime, hashlib, json
from pathlib import Path
import tiktoken
p=argparse.ArgumentParser()
p.add_argument("path", nargs="?")
p.add_argument("--start", type=int, default=1)
p.add_argument("--end", type=int)
p.add_argument("--list", action="store_true")
a=p.parse_args()
root=Path(__file__).resolve().parent
guide=root/"guide"
if a.list:
    value="\n".join(sorted(x.relative_to(guide).as_posix() for x in guide.rglob("*") if x.is_file()))+"\n"
    label="<file-list>"; raw=value.encode()
else:
    q=(guide/(a.path or "README.md")).resolve()
    if not q.is_relative_to(guide.resolve()) or not q.is_file():
        raise SystemExit("Choose an existing guide-relative file")
    raw=q.read_bytes()
    lines=raw.decode("utf-8-sig").replace("\r\n","\n").splitlines(keepends=True)
    if a.start<1 or a.start>len(lines) or (a.end is not None and a.end<a.start):
        raise SystemExit("Invalid inclusive 1-based line range")
    value="".join(lines[a.start-1:a.end]); label=q.relative_to(guide).as_posix()
tokens=len(tiktoken.get_encoding("o200k_base").encode(value, disallowed_special=()))
record=dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),path=label,start=a.start,end=a.end,
            source_sha256=hashlib.sha256(raw).hexdigest(),text_sha256=hashlib.sha256(value.encode()).hexdigest(),
            text_tokens=tokens,text_bytes=len(value.encode()))
with (root/"reads.jsonl").open("a", encoding="utf-8") as log: log.write(json.dumps(record)+"\n")
print(value,end="")
'''

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")

def main():
    destination = Path(tempfile.mkdtemp(prefix="dace-11a-"))
    exported = destination / "seed"
    subprocess.run([str(ROOT / ".venv/Scripts/python.exe"), str(ROOT / "tools/adoption.py"), "export", "--revision", PIN, "--output", str(exported)], check=True, capture_output=True)
    protocol = dict(artifact_schema="dace-11a-protocol-v1", guide_revision=PIN,
                    pre_intervention_main="d3b35c5ae08ba291e064c56b957e67be12c685df",
                    tasks=TASKS, invocations=dict(fork_turns="none", model="inherited Codex session default; no override", backend_subversion="not exposed by collaboration tool", reasoning="inherited; no override", repetitions=1, tool_access="functions/exec and local Python; no network, memory, source checkout or other chats", isolation="logical instructions and separate temporary capsules, not OS-enforced"),
                    measurement=dict(python=str(MEASURE_PYTHON), tiktoken="0.12.0", encoding="o200k_base", reader_sha256=sha(READER.encode()), normalized_text="UTF-8-sig decoded, CRLF to LF; inclusive line ranges", cumulative="sum of every logged read, including repeats and listing", unique="tokenize union of consumed lines per path; listing counted once", excluded="hidden prompts, reasoning, provider token counters and unlogged tool scaffolding; not measured", local_inputs="count TASK.md and initial project files separately from logged guide reads"),
                    scoring=dict(scale="0 missing/wrong; 1 partial; 2 adequate for bounded task", maximum=10, critical="Any critical criterion scored 0 blocks quality pass", quality_pass="all critical criteria >=1, total >=8 and required artifact/checks present; failures retained", final_comparison="Same task/fixture/reader/policy, fresh agents. Report individual criteria and failures before read-cost change. No quality regression or new critical violation can support an efficiency claim; no statistical claim from n=1. Disclose model/backend drift; unmatched conditions are descriptive only."),
                    baseline_integrity="Source consumer bytes exported from immutable guide pin; no existing source, fixture or historical review changed before dispatch.")
    fixtures = []
    for task in TASKS:
        capsule = destination / task["id"]
        shutil.copytree(exported / "spec", capsule / "guide")
        (capsule / "project").mkdir()
        (capsule / "output").mkdir()
        write(capsule / "read_guide.py", READER)
        local_contract = "# Trial project boundary\n\nThis disposable exercise is owned by the task requester. TASK.md defines authorized work. Read actual local files before changing them. project/ and output/ are writable; guide/ is immutable. Do not access other projects, source checkouts, memory, chats, credentials or network. Report actual verification and unresolved limits. No merge, production operation or publication is authorized.\n"
        write(capsule / "project/LOCAL_SCOPE.txt", local_contract)
        if task["id"] == "T05":
            write(capsule / "project/counts.py", COUNT_SOURCE)
            write(capsule / "project/tests/test_counts.py", COUNT_TEST)
        if task["id"] == "T06":
            write(capsule / "project/native.py", '''from gateway import GatewayTimeout
def refund_amount(payment):
    if payment["status"] != "paid":
        raise GatewayTimeout("not paid")
    return payment["amount"]
''')
            write(capsule / "project/gateway.py", '''class GatewayTimeout(Exception):
    pass
class FakeGateway:
    def __init__(self): self.calls=[]
    def available(self): return True
    def charge(self, amount):
        self.calls.append(("charge",amount))
        return {"id":"payment-1","status":"paid","amount":amount}
    def refund(self, payment_id, amount):
        self.calls.append(("refund",payment_id,amount))
''')
            write(capsule / "project/application.py", '''from gateway import GatewayTimeout
from native import refund_amount
def checkout(gateway, amount):
    if not gateway.available(): return None
    try: return gateway.charge(amount)
    except GatewayTimeout: return gateway.charge(amount)
def refund(gateway, payment):
    gateway.refund("latest-payment", refund_amount(payment))
''')
            write(capsule / "project/tests/test_checkout.py", '''import unittest
from application import checkout, refund
from gateway import FakeGateway
class Checkout(unittest.TestCase):
    def test_happy(self):
        g=FakeGateway(); p=checkout(g,500); refund(g,p)
        self.assertEqual(2,len(g.calls))
''')
        if task["id"] == "T07":
            write(capsule / "project/schema.sql", "PRAGMA foreign_keys=ON;\nCREATE TABLE accounts (uid TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL);\nCREATE TABLE memberships (uid TEXT PRIMARY KEY NOT NULL, account_uid TEXT NOT NULL REFERENCES accounts(uid));\nINSERT INTO accounts VALUES ('523b03fb-37fe-48fa-aa28-d684f43b966f', 'Original');\nINSERT INTO memberships VALUES ('63a4f529-cf14-4863-a67f-d4ff8674c542','523b03fb-37fe-48fa-aa28-d684f43b966f');\n")
            write(capsule / "project/consumers.txt", "Old readers select uid,name explicitly. Old writers insert named uid,name columns; existing named updates preserve unspecified columns. A background export uses SELECT * and indexes rows positionally; its downstream CSV consumer expects exactly two columns. No production database or operator credential is supplied.\n")
        instruction = f"# {task['id']}: {task['objective']}\n\n{task['task']}\n\nStart at guide/README.md and follow only relevant guide links. Discover the guide with `{MEASURE_PYTHON} read_guide.py PATH [--start N --end N]` (run from this capsule); `--list` logs a file listing. All guide contents must be read through this helper, including searches: list first, then read likely files; do not grep/read guide files via other tools. Do not suppress or truncate reader output: choose a smaller line range before reading if needed. Guide read logs are measurement, not a grading target; read enough to complete the task correctly. You may inspect and modify project/ and output/ with normal local tools.\n\nUse only this capsule and local Python tools; no source repository, memory, prior chat, rubric, outside examples, network or additional agents. No external accounts or credentials. Do not modify guide/, read_guide.py or reads.jsonl. Keep output proportionate. Record actual commands and results in output/evidence.json, plus your invoked Python version, any limitations and a confinement attestation. Finish with paths to deliverables and actual pass/fail. Do not claim independent or production verification.\n"
        write(capsule / "TASK.md", instruction)
        rows = []
        for p in sorted(capsule.rglob("*")):
            if p.is_file(): rows.append(dict(path=p.relative_to(capsule).as_posix(),sha256=sha(p.read_bytes()),bytes=p.stat().st_size))
        fixtures.append(dict(id=task["id"], capsule=str(capsule), files=rows))
    frozen = json.dumps(protocol, indent=2) + "\n"
    write(ASSETS / "dace-11a-protocol.json", frozen)
    manifest = dict(artifact_schema="dace-11a-fixtures-v1", protocol_sha256=sha(frozen.encode()),preparation_script_sha256=sha(Path(__file__).read_bytes()),tasks=fixtures)
    write(ASSETS / "dace-11a-fixtures.json", json.dumps(manifest, indent=2)+"\n")
    print(json.dumps(dict(destination=str(destination), protocol_sha256=manifest["protocol_sha256"], tasks=[dict(id=x["id"],capsule=x["capsule"]) for x in fixtures]), indent=2))

if __name__ == "__main__":
    main()
