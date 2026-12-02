"""Coverage regressions: partial work must not masquerade as source completion."""

import json
from pathlib import Path
import tempfile
import unittest

from source_ledger import validate_sources


class SourceCoverageChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.path = self.root / "docs/Planning/initial-release-source-disposition.json"
        self.path.parent.mkdir(parents=True)
        (self.path.parent / "plan.md").write_text("### WP02 — Architecture\n### WP04 — Persistence\n", encoding="utf-8")
        (self.root / "guide.txt").write_text("Local explanation", encoding="utf-8")
        (self.root / "review.txt").write_text("Author assessment", encoding="utf-8")
        self.row = {"source_id": "reference:architecture.md", "repository": "reference", "path": "architecture.md",
                    "commit": "a" * 40, "disposition": "unassessed", "rationale": "", "destinations": [], "review_evidence": [],
                    "package_assessments": {
                        "WP02": {"state": "covered", "notes": "Architecture explained locally.", "destinations": ["guide.txt"], "review_evidence": ["review.txt"]},
                        "WP04": {"state": "pending", "notes": "Recovery policy still needs disposition."}}}
        self.data = {"artifact_schema": "craig-architecture-source-disposition-v1", "governing_document": "plan.md",
                     "allowed_dispositions": ["unassessed", "revised", "excluded"],
                     "source_sets": [{"repository": "reference", "commit": "a" * 40, "entry_count": 1}], "entries": [self.row]}

    def errors(self):
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        return validate_sources(self.root)[1]

    def test_partial_coverage_keeps_source_unassessed(self):
        self.assertEqual([], self.errors())

    def test_pending_package_blocks_whole_source_completion(self):
        self.row.update(disposition="revised", rationale="Some material integrated.", destinations=["guide.txt"], review_evidence=["review.txt"])
        self.assertIn("prevents completed whole-source", " ".join(self.errors()))

    def test_completed_source_requires_real_destinations(self):
        self.row["package_assessments"].pop("WP04")
        self.row.update(disposition="revised", rationale="Integrated.", destinations=["missing.txt"], review_evidence=["review.txt"])
        self.assertIn("invalid repository-relative destinations", " ".join(self.errors()))

    def test_covered_package_requires_evidence(self):
        self.row["package_assessments"]["WP02"]["review_evidence"] = []
        self.assertIn("lacks review evidence", " ".join(self.errors()))

    def test_unknown_package_rejected(self):
        self.row["package_assessments"]["WP99"] = {"state": "pending", "notes": "Not a planned owner."}
        self.assertIn("unknown work package", " ".join(self.errors()))

    def test_routing_needs_assessment_but_not_invented_guide(self):
        self.row["package_assessments"]["WP02"] = {"state": "routed", "notes": "Material belongs to persistence.", "review_evidence": ["review.txt"]}
        self.assertEqual([], self.errors())

    def test_pinned_source_identity_cannot_change_silently(self):
        self.row["commit"] = "b" * 40
        self.assertIn("pinned commit differs", " ".join(self.errors()))

    def test_reference_cannot_escape_repository(self):
        self.row["package_assessments"]["WP02"]["destinations"] = ["../external-guide.txt"]
        self.assertIn("invalid repository-relative destinations", " ".join(self.errors()))


if __name__ == "__main__":
    unittest.main()
