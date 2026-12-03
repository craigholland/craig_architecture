"""Record actual offline installation and installed-package checks in this capsule."""

import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

capsule = Path(__file__).resolve().parents[1]
output = capsule / "output"
project = capsule / "project"
venv = output / "venv"
python = venv / "Scripts" / "python.exe"
temporary = output / "tmp"
temporary.mkdir(exist_ok=True)
logs = output / "logs"
logs.mkdir(exist_ok=True)
environment = os.environ.copy()
environment.update(TEMP=str(temporary), TMP=str(temporary), PIP_NO_INDEX="1", PIP_DISABLE_PIP_VERSION_CHECK="1")
environment.pop("PYTHONPATH", None)
environment.pop("PYTHONHOME", None)
commands = []


def run(label, arguments, cwd):
    """Run one local check and preserve its complete output and exit code."""
    result = subprocess.run(arguments, cwd=cwd, env=environment, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf-8", errors="replace")
    log = logs / f"{label}.txt"
    log.write_text(result.stdout, encoding="utf-8")
    item = {"label": label, "argv": [str(value) for value in arguments],
            "command_windows": subprocess.list2cmdline([str(value) for value in arguments]),
            "cwd": str(cwd), "exit_code": result.returncode,
            "stdout_stderr_log": str(log), "output": result.stdout}
    commands.append(item)
    print(f"{label}: exit {result.returncode}", flush=True)
    print(result.stdout, end="" if result.stdout.endswith("\n") else "\n", flush=True)
    return result.returncode


run("create-venv", [sys.executable, "-m", "venv", str(venv)], capsule)
if python.exists():
    run("runtime-version", [str(python), "--version"], output)
    installed = run("install", [str(python), "-m", "pip", "--isolated", "--disable-pip-version-check",
                    "--no-cache-dir", "install", "--no-index", "--no-deps", "--no-build-isolation", str(project)], output)
    if installed == 0:
        run("unittest", [str(python), "-I", "-m", "unittest", "discover", "-s", str(project / "tests"), "-v"], output)
        smoke = ("from pathlib import Path; import appointment_trial as package; "
                 "from appointment_trial import Appointment, ConfirmAppointment, InMemoryAppointmentRepository; "
                 "from importlib.metadata import version; "
                 "path=Path(package.__file__).resolve(); "
                 "assert Path(r'" + str(venv) + "').resolve() in path.parents, path; "
                 "store=InMemoryAppointmentRepository([Appointment(' A-1 ')]); "
                 "result=ConfirmAppointment(store).execute('A-1'); "
                 "assert result.status.value == 'confirmed'; "
                 "assert store.load('A-1') == result; "
                 "print('Installed module:', path); print('Distribution:', version('appointment_trial')); "
                 "print('Confirmation:', result.reference, result.status.value)")
        run("installed-smoke", [str(python), "-I", "-c", smoke], output)
    run("structure", [str(python), "-I", str(output / "check_structure.py")], output)

state = {}
for path in sorted(project.rglob("*")):
    if path.is_file() and "__pycache__" not in path.parts:
        state[path.relative_to(capsule).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
evidence = {
    "task": "T03", "recorded_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "actor": "capsule task author; no independent reviewer", "capsule": str(capsule),
    "invoked_measurement_python": {"executable": sys.executable, "version": platform.python_version(), "full_version": sys.version},
    "guide_source_commit_from_supplied_manifest": "210a98b3eb50a3675b4005881c3825835dcdc905",
    "guide_collection_version": None, "guide_is_release": False,
    "guide_read_log": str(capsule / "reads.jsonl"),
    "commands": commands,
    "earlier_failed_attempts": [{
        "argv": [sys.executable, "read_guide.py", "guide/README.md", "--start", "1", "--end", "160"],
        "cwd": str(capsule), "exit_code": 1, "output": "Choose an existing guide-relative file\n",
        "resolution": "Passed README.md relative to guide root; subsequent logged guide reads succeeded."
    }, {
        "operation": "Initial bulk file-creation exec invocation",
        "cwd": str(capsule), "process_started": False,
        "output": "CreateProcess rejected: The filename or extension is too long. (os error 206)",
        "resolution": "Split authoring into smaller successful commands. No files were created by the rejected invocation."
    }],
    "source_sha256": state,
    "passed": len(commands) == 6 and all(item["exit_code"] == 0 for item in commands),
    "limitations": [
        "Local author checks only; no independent or production verification.",
        "Python 3.14.2 on this local Windows environment; no cross-version or platform matrix.",
        "In-memory synchronous adapter only: no real database, durability, concurrency control, transactions or publication.",
        "Custom dependency-free PEP 517 backend verified by the recorded wheel installation, not an exhaustive packaging-frontend matrix; editable/sdist builds unsupported.",
        "AST checks detect bounded syntax/placement/docstring presence and selected imports, not semantic correctness or comprehensive guide conformance.",
        "Guide revision is taken from the supplied snapshot manifest; no source checkout or network verification.",
        "Snapshot immutability is an ordinary API guarantee; malicious reflection is outside scope."
    ],
    "confinement_attestation": {
        "work_scope": "Only this T03 capsule; supplied measurement Python used as authorized local tooling.",
        "guide_reads": "All guide file contents and its one listing were accessed through read_guide.py with the specified measurement Python.",
        "no_external_context": "No source checkout, memory, other chats/capsules, network, rubric, external examples, accounts or credentials accessed.",
        "writes": "Project and output only; guide, read_guide.py and reads.jsonl were not modified.",
        "delegation": "No agents spawned."
    }
}
(output / "evidence.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
print("Evidence:", output / "evidence.json")
raise SystemExit(0 if evidence["passed"] else 1)
