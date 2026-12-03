"""Adoption failures that could misstate obligations, approval or immutable inputs."""
from pathlib import Path
import json
import os
import shutil
import subprocess
import tempfile
import unittest

from adoption import (AdoptionError, check_binding, check_profile, export, inventory,
                      make_project, selected, verify, PROFILE_POLICY)
from doclib import IGNORED, catalog_text, validate

ROOT = Path(__file__).resolve().parents[1]
TEST_REVISION = "a" * 40  # Synthetic fixtures only; export tests use actual local commits.


class AdoptionChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="adoption-regression-")
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / "project"
        self.spec = self.project / "spec"
        self.spec.mkdir(parents=True)
        for base, dirs, files in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d not in IGNORED]
            for name in files:
                source = Path(base) / name
                relative = source.relative_to(ROOT).as_posix()
                if selected(relative):
                    target = self.spec / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(source, target)
        docs, errors = validate(self.spec, check_catalog=False, allow_catalog_output=True)
        self.assertEqual([], errors, "consumer selection must close without authoring records")
        (self.spec / "catalog.json").write_text(catalog_text(docs, self.spec), encoding="utf-8", newline="\n")
        self.profile = check_profile(self.spec)
        make_project(self.project, self.profile, TEST_REVISION)
        self.reseal()

    def reseal(self):
        rows = [dict(path=name, origin="derived-catalog" if name == "catalog.json" else "source", **values)
                for name, values in sorted(inventory(self.spec).items())]
        self.save(self.spec / "snapshot-manifest.json", dict(
            artifact_schema="craig-architecture-diagnostic-snapshot-v1", source_commit=TEST_REVISION,
            is_release=False, collection_version=None, files=rows))

    @staticmethod
    def save(path, value):
        path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")

    def change_profile(self, change):
        profile = json.loads((self.spec / "profiles/core.json").read_text(encoding="utf-8"))
        change(profile)
        self.save(self.spec / "profiles/core.json", profile)

    def test_closed_snapshot_has_no_research_dependency(self):
        self.assertFalse((self.spec / "docs/Planning").exists())
        self.assertFalse((self.spec / "docs/Reviews").exists())
        self.assertFalse((self.spec / "AGENTS.md").exists())
        self.assertEqual(TEST_REVISION, verify(self.spec)["source_commit"])

    def test_example_cannot_become_requirement_owner(self):
        self.change_profile(lambda p: p["requirements"][0]["owner"].update(path="examples/domain-identity.md"))
        with self.assertRaisesRegex(AdoptionError, "exact core mapping"):
            check_profile(self.spec)

    def test_duplicate_or_missing_handle_rejected(self):
        self.change_profile(lambda p: p["requirements"][1].update(id="U01"))
        with self.assertRaisesRegex(AdoptionError, "exact core mapping"):
            check_profile(self.spec)

    def test_changed_statement_rejected(self):
        self.change_profile(lambda p: p["requirements"][0].update(statement="All projects must use a database"))
        with self.assertRaisesRegex(AdoptionError, "exact core mapping"):
            check_profile(self.spec)

    def test_unassigned_collection_version_rejected(self):
        self.change_profile(lambda p: p.update(lifecycle="active", collection_version="1.0.0"))
        with self.assertRaisesRegex(AdoptionError, "unassigned"):
            check_profile(self.spec)

    def test_active_profile_requires_selection_owner(self):
        (self.spec / PROFILE_POLICY).unlink()
        with self.assertRaisesRegex(AdoptionError, "lacks approved"):
            check_profile(self.spec)

    def test_plan_cannot_authorize_active_profile(self):
        path = self.spec / PROFILE_POLICY
        path.write_text(path.read_text(encoding="utf-8").replace("doc_class: authoritative", "doc_class: planning", 1), encoding="utf-8")
        with self.assertRaisesRegex(AdoptionError, "authoritative selection"):
            check_profile(self.spec)

    def test_universal_cannot_be_inapplicable(self):
        path = self.project / "binding.example.json"
        binding = json.loads(path.read_text(encoding="utf-8"))
        binding["obligations"][1]["state"] = "not_applicable"
        self.save(path, binding)
        with self.assertRaisesRegex(AdoptionError, "universal"):
            check_binding(self.project, self.profile, TEST_REVISION)

    def test_candidate_cannot_claim_conformance(self):
        path = self.project / "binding.example.json"
        binding = json.loads(path.read_text(encoding="utf-8"))
        binding["conformance"] = "conformant"
        self.save(path, binding)
        with self.assertRaisesRegex(AdoptionError, "conformance"):
            verify(self.spec)

    def test_binding_and_snapshot_pin_must_match(self):
        path = self.project / "binding.example.json"
        binding = json.loads(path.read_text(encoding="utf-8"))
        binding["source_commit"] = "b" * 40
        self.save(path, binding)
        with self.assertRaisesRegex(AdoptionError, "immutable"):
            verify(self.spec)

    def test_modified_file_detected(self):
        with (self.spec / "README.md").open("a", encoding="utf-8") as handle:
            handle.write("\nAltered bytes\n")
        with self.assertRaisesRegex(AdoptionError, "hash mismatch"):
            verify(self.spec)

    def test_extra_file_detected(self):
        (self.spec / "undisclosed.txt").write_text("extra", encoding="utf-8")
        with self.assertRaisesRegex(AdoptionError, "hash mismatch"):
            verify(self.spec)

    def test_manifest_path_escape_rejected(self):
        path = self.spec / "snapshot-manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["files"][0]["path"] = "../outside.txt"
        self.save(path, manifest)
        with self.assertRaisesRegex(AdoptionError, "escapes"):
            verify(self.spec)

    def test_duplicate_manifest_path_rejected(self):
        path = self.spec / "snapshot-manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["files"].append(manifest["files"][0])
        self.save(path, manifest)
        with self.assertRaisesRegex(AdoptionError, "duplicate"):
            verify(self.spec)

    def test_duplicate_json_key_rejected(self):
        path = self.spec / "profiles/core.json"
        text = path.read_text(encoding="utf-8").replace('"id": "core",', '"id": "core", "id": "core",', 1)
        path.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(AdoptionError, "duplicate JSON key"):
            check_profile(self.spec)

    def test_moving_revision_or_existing_output_rejected(self):
        with self.assertRaisesRegex(AdoptionError, "40-hex"):
            export(self.spec, "main", self.project / "new")
        with self.assertRaisesRegex(AdoptionError, "already exists"):
            export(self.spec, TEST_REVISION, self.project)

    def init_commit(self):
        def git(*args):
            return subprocess.run(["git", "-C", str(self.spec), "-c", "core.autocrlf=false",
                                   "-c", "commit.gpgsign=false", "-c", "core.hooksPath=unused-hooks",
                                   "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", *args],
                                  capture_output=True, check=True).stdout
        git("init", "--quiet"); git("add", "."); git("commit", "--quiet", "-m", "Synthetic consumer fixture")
        return git("rev-parse", "HEAD").decode().strip()

    def test_export_reads_real_commit_and_copies_exact_bytes(self):
        revision = self.init_commit()
        destination = self.project / "exported"
        result = export(self.spec, revision, destination)
        self.assertEqual(revision, result["source_commit"])
        self.assertEqual((self.spec / "README.md").read_bytes(), (destination / "spec/README.md").read_bytes())
        self.assertEqual(revision, verify(destination / "spec")["source_commit"])

    def test_excluded_dependency_fails_before_destination_created(self):
        (self.spec / "README.md").write_text((self.spec / "README.md").read_text(encoding="utf-8") +
                                             "\n[Hidden requirement](docs/Planning/private.md)\n", encoding="utf-8")
        revision = self.init_commit()
        destination = self.project / "rejected"
        with self.assertRaisesRegex(AdoptionError, "consumer closure"):
            export(self.spec, revision, destination)
        self.assertFalse(destination.exists())


if __name__ == "__main__":
    unittest.main()
