"""Regressions for false authority, stale navigation, and malformed artifacts."""

from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
import io
import json
import subprocess
import sys
import tempfile
import unittest

from doclib import DocumentError, anchors, catalog_text, read_document, validate, visible_markdown
from source_ledger import validate_sources
from docs import main


BODY = """# Example

## Purpose

Explain the example.

## Scope

This fixture.

## Binding Decisions

Use the defined boundary.

## Constraints

Keep scope explicit.

## Non-Goals

No external authority.

## Related Artifacts

"""
HEADER = """---
id: example
title: Example
summary: A checkable example.
doc_class: authoritative
template_refs:
  metadata: base_metadata@1.0.0
  content: authoritative_content@1.0.0
status: active
created: 2026-12-02
last_reviewed: 2026-12-02
owners: [owner]
tags: []
related: []
supersedes: []
---
"""


class NativeTemplateIds(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.template = self.root / "bad-template.md"
        self.catalog = self.root / "catalog.json"

    def write_template(self, id_line):
        self.template.write_text(
            "---\n" + id_line
            + "template_kind: metadata\ntemplate_version: 1.0.0\n"
            "status: active\nsupersedes: []\n---\n# Invalid native identity\n",
            encoding="utf-8",
        )

    def test_validator_and_direct_catalog_share_native_id_diagnostic(self):
        cases = (
            ("", "missing native template ID"),
            ("template_id: invalid-template-id\n", "must match"),
            ("template_id: ''\n", "must match"),
            ("template_id: 42\n", "must be text"),
            ("template_id: true\n", "must be text"),
            ("template_id: [invalid]\n", "must be text"),
            ("template_id: {invalid: id}\n", "must be text"),
            ("template_id: null\n", "must be text"),
        )
        for id_line, diagnostic in cases:
            with self.subTest(id_line=id_line):
                self.write_template(id_line)
                docs, errors = validate(self.root, check_catalog=False)
                self.assertEqual(1, len(errors))
                self.assertTrue(errors[0].startswith("bad-template.md: "))
                self.assertIn(diagnostic, errors[0])
                with self.assertRaises(DocumentError) as caught:
                    catalog_text(docs, self.root)
                self.assertEqual(errors[0], str(caught.exception))
                self.assertFalse(self.catalog.exists())

    def test_cli_rejects_invalid_native_id_with_or_without_existing_catalog(self):
        cases = (
            ("", "missing native template ID"),
            ("template_id: invalid-template-id\n", "invalid native template ID"),
            ("template_id: [invalid]\n", "invalid native template ID"),
        )
        cli = Path(__file__).with_name("docs.py")
        for existing in (False, True):
            if existing:
                self.catalog.write_bytes(b"{}\n")
            for id_line, diagnostic in cases:
                self.write_template(id_line)
                for command in (("check",), ("catalog", "--check"), ("catalog",)):
                    with self.subTest(existing=existing, id_line=id_line, command=command):
                        before = {path.name: path.read_bytes() for path in self.root.iterdir()}
                        result = subprocess.run(
                            [sys.executable, "-B", str(cli), *command, "--root", str(self.root)],
                            capture_output=True, text=True, timeout=15, check=False,
                        )
                        self.assertEqual(1, result.returncode, result.stderr)
                        self.assertIn("bad-template.md: " + diagnostic, result.stderr)
                        self.assertNotIn("Traceback", result.stderr)
                        self.assertNotIn("Wrote", result.stdout)
                        self.assertEqual(before, {path.name: path.read_bytes() for path in self.root.iterdir()})

    def test_invalid_id_cannot_satisfy_template_reference(self):
        self.write_template("template_id: invalid-template-id\n")
        (self.root / "README.md").write_text(
            HEADER.replace("base_metadata@1.0.0", "invalid-template-id@1.0.0") + BODY,
            encoding="utf-8",
        )
        _, errors = validate(self.root, check_catalog=False)
        self.assertIn("README.md: unresolved metadata template: invalid-template-id@1.0.0", errors)

    def test_valid_native_id_keeps_catalog_representation(self):
        self.write_template("template_id: valid_template42\n")
        docs, errors = validate(self.root, check_catalog=False)
        self.assertEqual([], errors)
        self.assertEqual(
            [{"id": "valid_template42", "version": "1.0.0", "kind": "metadata", "path": "bad-template.md"}],
            json.loads(catalog_text(docs, self.root))["templates"],
        )


class DocumentationChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.path = self.root / "README.md"
        self.path.write_text(HEADER + BODY, encoding="utf-8")
        for name, kind, extra in (("base_metadata", "metadata", ""), ("authoritative_content", "content", "applies_to: [authoritative]\n"), ("general_content", "content", "applies_to: [reviews, exploratory, releases]\n")):
            (self.root/f"{name}.md").write_text(f"---\ntemplate_id: {name}\ntemplate_kind: {kind}\ntemplate_version: 1.0.0\nstatus: active\nsupersedes: []\n{extra}---\n# Template\n", encoding="utf-8")

    def errors(self):
        return validate(self.root, check_catalog=False)[1]

    def change(self, before, after):
        self.path.write_text(self.path.read_text(encoding="utf-8").replace(before, after), encoding="utf-8")

    def test_valid_yaml_and_structure(self):
        self.assertEqual([], self.errors())

    def test_yaml_multiline_and_quoted_colons(self):
        self.change("summary: A checkable example.", "summary: >\n  A complete sentence with a colon: this is text.")
        self.assertEqual([], self.errors())

    def test_duplicate_yaml_keys_rejected(self):
        self.change("id: example", "id: example\nid: other")
        self.assertIn("duplicate YAML key", " ".join(self.errors()))

    def test_unsafe_yaml_tag_rejected(self):
        self.change("summary: A checkable example.", "summary: !!python/object:builtins.object {}")
        self.assertIn("invalid safe YAML", " ".join(self.errors()))

    def test_invalid_metadata_type_reported(self):
        self.change("doc_class: authoritative", "doc_class: [authoritative]")
        self.assertIn("invalid doc_class", " ".join(self.errors()))

    def test_missing_required_metadata(self):
        self.change("owners: [owner]\n", "")
        self.assertIn("missing fields", " ".join(self.errors()))

    def test_unknown_axis_reported(self):
        self.change("id: example", "id: example\nauthority_level: supreme")
        self.assertIn("unrecognized metadata", " ".join(self.errors()))

    def test_invalid_review_date(self):
        self.change("last_reviewed: 2026-12-02", "last_reviewed: 2026-11-02")
        self.assertIn("predates", " ".join(self.errors()))

    def test_duplicate_id(self):
        (self.root/"other.md").write_text(HEADER + BODY, encoding="utf-8")
        self.assertIn("duplicate document ID", " ".join(self.errors()))

    def test_class_body_mismatch(self):
        self.change("## Constraints", "## Notes")
        self.assertIn("body sections", " ".join(self.errors()))

    def test_authoritative_topics_do_not_become_document_classes(self):
        for topic in ("Planning", "Reviews", "Exploratory", "Releases"):
            with self.subTest(topic=topic):
                target = self.root/"docs"/"Authoritative"/"Canon"/topic/"README.md"
                target.parent.mkdir(parents=True, exist_ok=True)
                self.path.rename(target)
                self.path = target
                self.assertEqual([], self.errors())

    def test_actual_class_region_still_rejects_wrong_class(self):
        for region in ("Planning", "Reviews", "Exploratory", "Releases"):
            with self.subTest(region=region):
                target = self.root/"docs"/region/"Authoritative"/"README.md"
                target.parent.mkdir(parents=True, exist_ok=True)
                self.path.rename(target)
                self.path = target
                self.assertIn(f"folder/class disagreement: {region}", " ".join(self.errors()))

    def test_fenced_examples_do_not_override_metadata_or_headings(self):
        self.change("Use the defined boundary.", "````md\n# Example\n```yaml\n  content: planning_content@9.9.9\n```\n## Wrong\n````")
        self.assertEqual([], self.errors())

    def test_unclosed_outer_fence(self):
        with self.assertRaises(DocumentError):
            visible_markdown("````md\n```yaml\n```\n")

    def test_missing_template_revision(self):
        self.change("content: authoritative_content@1.0.0", "content: authoritative_content@2.0.0")
        self.assertIn("unresolved content", " ".join(self.errors()))

    def test_wrong_template_kind(self):
        self.change("content: authoritative_content@1.0.0", "content: base_metadata@1.0.0")
        self.assertIn("unresolved content", " ".join(self.errors()))

    def test_broken_local_link(self):
        self.change("This fixture.", "[Missing](missing.md)")
        self.assertIn("broken local link", " ".join(self.errors()))

    def test_valid_and_invalid_fragment(self):
        self.change("This fixture.", "[Purpose](#purpose)")
        self.assertEqual([], self.errors())
        self.change("#purpose)", "#absent)")
        self.assertIn("missing local fragment", " ".join(self.errors()))

    def test_duplicate_heading_anchors(self):
        self.assertEqual({"same", "same-1"}, anchors("## Same\n## Same"))

    def test_reference_definition_and_undefined_use(self):
        self.change("This fixture.", "[Purpose][p]\n\n[p]: #purpose")
        self.assertEqual([], self.errors())
        self.change("[p]: #purpose", "[q]: #purpose")
        self.assertIn("undefined reference", " ".join(self.errors()))

    def test_balanced_parentheses_and_spaces_in_local_paths(self):
        (self.root/"asset (draft).txt").write_text("fixture", encoding="utf-8")
        self.change("This fixture.", "[Asset](<asset (draft).txt>)")
        self.assertEqual([], self.errors())

    def test_external_authority_rejected(self):
        self.change("This fixture.", "[Rule](https://example.org/standard)")
        self.assertIn("external reference", " ".join(self.errors()))

    def test_research_dependency_rejected(self):
        research = self.root/"docs/studies"
        research.mkdir(parents=True)
        (research/"input.txt").write_text("research", encoding="utf-8")
        self.change("This fixture.", "[Research](docs/studies/input.txt)")
        self.assertIn("guide depends on research", " ".join(self.errors()))

    def test_historical_framing_rejected(self):
        self.change("This fixture.", "Follow the Old Coots implementation.")
        self.assertIn("historical source-project framing", " ".join(self.errors()))

    def test_catalog_detects_stale_summary(self):
        docs, errors = validate(self.root, check_catalog=False)
        self.assertFalse(errors)
        (self.root/"catalog.json").write_text(catalog_text(docs, self.root), encoding="utf-8")
        self.assertEqual([], validate(self.root)[1])
        self.change("summary: A checkable example.", "summary: Changed content.")
        self.assertIn("missing or stale", " ".join(validate(self.root)[1]))

    def test_frontmatter_parser_ignores_body_example(self):
        self.change("This fixture.", "```yaml\nstatus: superseded\n```")
        self.assertEqual("active", read_document(self.path).meta["status"])

    def test_catalog_can_bootstrap_its_declared_output(self):
        self.change("This fixture.", "[Navigation](catalog.json)")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(0, main(["catalog", "--root", str(self.root)]))
        self.assertTrue((self.root/"catalog.json").is_file())
        self.assertEqual([], validate(self.root)[1])

    def test_catalog_bootstrap_does_not_hide_other_missing_inputs(self):
        self.change("This fixture.", "[Navigation](catalog.json) [Missing](absent.md)")
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertNotEqual(0, main(["catalog", "--root", str(self.root)]))
        self.assertFalse((self.root/"catalog.json").exists())

    def test_contract_layout_missing_sections_reported(self):
        self.path.rename(self.root/"__ai__.md")
        self.assertIn("local contract sections", " ".join(self.errors()))

    def test_legacy_summary_rejected(self):
        self.change("summary: A checkable example.", "summary: Follow Simba's architecture.")
        self.assertIn("historical source-project framing", " ".join(self.errors()))

    def test_malformed_source_ledger_reports_error(self):
        path = self.root/"docs/Planning/initial-release-source-disposition.json"
        path.parent.mkdir(parents=True)
        path.write_text('{"entries": [null]}', encoding="utf-8")
        self.assertIn("source ledger requires", " ".join(validate_sources(self.root)[1]))

    def test_external_research_provenance_is_optional(self):
        header = HEADER.replace("id: example", "id: research").replace("doc_class: authoritative", "doc_class: exploratory").replace("content: authoritative_content", "content: general_content")
        body = "# Research\n\n## Context\n\nResearch only.\n\n## Content\n\n[Provenance](../unavailable-source/file.txt)\n\n## Notes Or Findings\n\nNon-binding.\n\n## Related Artifacts\n"
        path = self.root/"research.md"
        path.write_text(header+body, encoding="utf-8")
        self.assertEqual([], self.errors())
        path.write_text(header+body.replace("../unavailable-source/file.txt", "internal-missing.txt"), encoding="utf-8")
        self.assertIn("broken local link", " ".join(self.errors()))

    def test_malformed_supersession_is_reported_without_crash(self):
        self.change("supersedes: []", "supersedes: [{wrong: type}]")
        self.assertIn("supersedes must be a text list", " ".join(self.errors()))


if __name__ == "__main__":
    unittest.main()
