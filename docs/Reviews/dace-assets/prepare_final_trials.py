"""Prepare DACE-11B inputs without running actors or writing frozen evidence."""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from zipfile import ZipFile, ZipInfo


REPO = Path(__file__).resolve().parents[3]
ASSETS = "docs/Reviews/dace-assets"
SEED = "f86531e184baa7b14d6708de3238cb1e68bc84b5"
FINAL = "f4a75ba29d4c95b732707593c40e323d1f3237c4"
REVIEWED = "79b439a64b8918dcfce3fed875d157e77c476417"
TREE = "c17fe59cb639197600cd560defabfd0c5c4a489b"
PINS = {
    "prepare_baseline_trials.py": "8f93eb0938e00f9413a43b49b1bae4a9c38ac551cc61a1594b41bfe166ff731f",
    "dace-11a-protocol.json": "5062889df7c66e2e74e2863673917ea5f573462083278000c1c51101c71cc710",
    "dace-11a-fixtures.json": "d2d3a58b2f55ec4f98559b41158f28afe4502e34f5320ed5e6b34c971761c681",
}
MANIFEST = "dace-11b-preparation.json"
ARCHIVE = "dace-11b-pristine-inputs.zip"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def sha(value):
    return hashlib.sha256(value).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=REPO)


def inventory(root):
    rows = []
    for item in sorted(root.rglob("*")):
        require(not item.is_symlink(), f"Unexpected link in capsule: {item}")
        if item.is_file():
            raw = item.read_bytes()
            rows.append({"path": item.relative_to(root).as_posix(), "sha256": sha(raw), "bytes": len(raw)})
    return sorted(rows, key=lambda row: row["path"])


def read_frozen():
    files = {}
    for name, expected in PINS.items():
        raw = git("show", f"{SEED}:{ASSETS}/{name}")
        require(sha(raw) == expected, f"Frozen input hash mismatch: {name}")
        files[name] = raw
    return files


def adoption(*args):
    subprocess.run([sys.executable, "-B", str(REPO / "tools/adoption.py"), *args],
                   cwd=REPO, check=True)


def measure_environment(protocol):
    # Refuse to initialize the encoding unless the package's known offline cache
    # entry already exists. No trial reader or measurement log is executed here.
    probe = """import hashlib, importlib.metadata, json, os, pathlib, sys, tempfile
import tiktoken
from tiktoken import load
url = "https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
expected = "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"
directory = os.environ.get("TIKTOKEN_CACHE_DIR", os.environ.get("DATA_GYM_CACHE_DIR",
                           str(pathlib.Path(tempfile.gettempdir()) / "data-gym-cache")))
if not directory:
    raise SystemExit("Frozen tokenizer cache is disabled")
cache = pathlib.Path(directory) / hashlib.sha1(url.encode()).hexdigest()
if not cache.is_file() or hashlib.sha256(cache.read_bytes()).hexdigest() != expected:
    raise SystemExit("Frozen tokenizer cache missing or mismatched; no network attempt")
def offline(*args, **kwargs):
    raise RuntimeError("Network/cache-miss loading is disabled in preparation")
load.read_file = offline
enc = tiktoken.get_encoding("o200k_base")
print(json.dumps(dict(python=sys.version.split()[0],tiktoken=importlib.metadata.version("tiktoken"),
                      encoding=enc.name, cache_sha256=expected)))
"""
    command = [protocol["measurement"]["python"], "-B", "-c", probe]
    result = json.loads(subprocess.check_output(command, text=True))
    require(result["python"] == "3.14.2" and result["tiktoken"] == protocol["measurement"]["tiktoken"]
            and result["encoding"] == protocol["measurement"]["encoding"], "Frozen reader environment changed")
    return result


def regenerate_seeds(temp, frozen, protocol):
    """Invoke only the hash-pinned writer, with all writes redirected outside Git."""
    metadata = temp / "metadata"
    metadata.mkdir()
    source = metadata / "prepare_baseline_trials.py"
    source.write_bytes(frozen[source.name])
    seed_root = temp / "reconstructed"
    def allocate(*, prefix):
        require(prefix == "dace-11a-" and not seed_root.exists(), "Unexpected seed allocation")
        seed_root.mkdir()
        return str(seed_root)

    def export_original(argv, *, check, capture_output):
        expected = [str(REPO / ".venv/Scripts/python.exe"), str(REPO / "tools/adoption.py"),
                    "export", "--revision", protocol["guide_revision"], "--output", str(seed_root / "seed")]
        require(argv == expected and check and capture_output, "Unexpected seed writer subprocess")
        return subprocess.run([sys.executable, "-B", *expected[1:]], cwd=REPO,
                              check=True, capture_output=True)

    ns = {"__file__": str(source), "__name__": "_frozen_dace11a_preparation"}
    exec(compile(frozen[source.name], str(source), "exec"), ns)
    ns.update(ROOT=REPO, ASSETS=metadata, tempfile=SimpleNamespace(mkdtemp=allocate),
              subprocess=SimpleNamespace(run=export_original))
    with contextlib.redirect_stdout(io.StringIO()):
        ns["main"]()
    require((metadata / "dace-11a-protocol.json").read_bytes() == frozen["dace-11a-protocol.json"],
            "Reconstructed protocol differs; invocation or tokenizer path drift")
    return seed_root


def package_inputs(output, seeds, tasks, guide):
    capsules = output / "capsules"
    pristine = output / "pristine"
    capsules.mkdir(parents=True)
    pristine.mkdir()
    guide_rows = inventory(guide)
    files = []
    with ZipFile(output / ARCHIVE, "x") as archive:
        for task in tasks:
            name = task["id"]
            supplied = sorted(task["files"], key=lambda row: row["path"])
            original = seeds / name
            require(inventory(original) == supplied, f"{name} reconstructed baseline capsule differs")
            initial = [row for row in supplied if not row["path"].startswith("guide/")]
            held = pristine / name
            shutil.copytree(original, held)
            require(inventory(held) == supplied, f"{name} pristine copy drift")

            capsule = capsules / name
            capsule.mkdir()
            shutil.copytree(held / "project", capsule / "project")
            for p in ("TASK.md", "read_guide.py"):
                shutil.copyfile(held / p, capsule / p)
            (capsule / "output").mkdir()
            (capsule / "reads.jsonl").touch(exist_ok=False)
            shutil.copytree(guide, capsule / "guide")
            expected = [*initial, {"path": "reads.jsonl", "sha256": sha(b""), "bytes": 0},
                        *[dict(row, path="guide/" + row["path"]) for row in guide_rows]]
            require(inventory(capsule) == sorted(expected, key=lambda row: row["path"]),
                    f"{name} final capsule not an exact guide replacement")
            require(not any((capsule / "output").iterdir()), f"{name} output is not empty")
            require(inventory(held) == supplied, f"{name} pristine inputs changed during assembly")
            for row in initial:
                arcname = f"{name}/{row['path']}"
                raw = (held / row["path"]).read_bytes()
                archive.writestr(ZipInfo(arcname), raw)
                files.append((arcname, row, len(raw)))
    # Do not use the archived copies as the run directories.
    with ZipFile(output / ARCHIVE) as archive:
        require(archive.namelist() == [name for name, _, _ in files], "Pristine archive inventory mismatch")
        for name, row, size in files:
            raw = archive.read(name)
            require(len(raw) == size and sha(raw) == row["sha256"], f"Pristine archive digest mismatch: {name}")
    return guide_rows


def prepare(output):
    require(not output.exists() and not output.is_relative_to(REPO) and output.parent.is_dir(),
            "Output must be a new directory outside the source checkout, in an existing parent")
    require(git("rev-parse", FINAL + "^{tree}").decode().strip() == TREE
            and git("rev-parse", REVIEWED + "^{tree}").decode().strip() == TREE,
            "Final or reviewed guide tree differs from the pin")
    frozen = read_frozen()
    protocol = json.loads(frozen["dace-11a-protocol.json"])
    base_manifest = json.loads(frozen["dace-11a-fixtures.json"])
    tasks = base_manifest["tasks"]
    require(base_manifest["protocol_sha256"] == PINS["dace-11a-protocol.json"]
            and base_manifest["preparation_script_sha256"] == PINS["prepare_baseline_trials.py"]
            and [t["id"] for t in tasks] == [f"T{i:02d}" for i in range(1, 9)], "Frozen task/inventory mismatch")
    original_measure = protocol["measurement"]
    env = measure_environment(protocol)
    temp_parent = Path(tempfile.gettempdir()).resolve()
    with tempfile.TemporaryDirectory(prefix="dace11b-seed-", dir=temp_parent) as parent:
        temp = Path(parent).resolve()
        require(temp.parent == temp_parent and temp.name.startswith("dace11b-seed-"), "Invalid temporary root")
        seeds = regenerate_seeds(temp, frozen, protocol)
        final = temp / "final-guide"
        adoption("export", "--revision", FINAL, "--output", str(final))
        adoption("verify", "--snapshot", str(final / "spec"))
        for task in tasks:
            original = seeds / task["id"]
            require(sha((original / "read_guide.py").read_bytes()) == original_measure["reader_sha256"],
                    f"{task['id']} reader mismatch")
        guide_rows = package_inputs(output, seeds, tasks, final / "spec")
    require(not temp.exists(), "Temporary writer/export output survived cleanup")
    require(read_frozen() == frozen, "Frozen Git inputs no longer match")
    manifest = {
        "stage": "preparation_only",
        "seed_commit": SEED,
        "baseline_guide_commit": protocol["guide_revision"],
        "final_guide_commit": FINAL,
        "reviewed_pr_head": REVIEWED,
        "final_guide_tree": TREE,
        "frozen_input_sha256": PINS,
        "pristine_archive": ARCHIVE,
        "pristine_archive_sha256": sha((output / ARCHIVE).read_bytes()),
        "baseline_equality_scope": "All frozen initial manifest rows in all eight pristine capsules; final TASK, project and reader rows byte-identical separately.",
        "invocations": protocol["invocations"] | {"extra_quota": False},
        "measurement": original_measure,
        "observed_measure_environment": env,
        "final_guide_files": guide_rows,
        "tasks": [{"id": row["id"], "capsule": f"capsules/{row['id']}", "pristine": f"pristine/{row['id']}",
                   "initial_inputs": [p for p in row["files"] if not p["path"].startswith("guide/")],
                   "output_entries": 0, "reads_bytes": 0} for row in tasks],
        "limits": ["No actors, task answers, scores or guide reads run in preparation.",
                   "Rubric and prior submissions are outside capsules.",
                   "Reader/token counts retain the frozen local-observation limits; no provider totals.",
                   "Future collection must use actual new traces, not baseline event numbers or the old T07 repair."]
    }
    (output / MANIFEST).write_bytes((json.dumps(manifest, indent=2) + "\n").encode())
    print(f"Prepared {len(tasks)} capsules; {sum(len(t['initial_inputs']) for t in manifest['tasks'])} "
          f"unchanged non-guide input files; {len(guide_rows)} verified final guide files per capsule.")
    print(f"Pristine archive and manifest written to {output}; 8 empty logs and output directories; no actors.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    prepare(parser.parse_args().output.resolve())
