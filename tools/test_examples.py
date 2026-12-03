"""Behavioral regressions for misleading evidence and digest trust boundaries."""
from pathlib import Path
from copy import deepcopy
import json
import tempfile
import unittest
from check_examples import digest, strict_json, semantic_errors, validate


class EvidenceChecks(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]
        self.raw = (self.root/"examples/evidence/checks.example.json").read_bytes()
        self.e = strict_json(self.raw)
        self.f = strict_json((self.root/"examples/evidence/finalization.example.json").read_bytes())

    def errors(self):
        return semantic_errors(self.e, self.f, self.raw)

    def test_valid_fixture_schema_and_semantics(self):
        self.assertEqual([], validate(self.root))

    def test_canonical_json_is_key_order_and_line_ending_independent(self):
        self.assertEqual(digest(b'{"b":2,\r\n"a":1}', "canonical-json"), digest(b'{"a":1,"b":2}', "canonical-json"))

    def test_raw_and_text_bases_are_distinct(self):
        self.assertEqual(digest(b'a\r\nb\rc', 'normalized-text'), digest(b'a\nb\nc', 'raw-bytes'))
        self.assertNotEqual(digest(b'a\r\n', 'raw-bytes'), digest(b'a\n', 'raw-bytes'))
        with self.assertRaises(UnicodeDecodeError):
            digest(b'\xff', 'normalized-text')

    def test_duplicate_and_nonfinite_json_rejected(self):
        for raw in (b'{"a":1,"a":2}', b'{"a":NaN}', b'{"a":1e999}'):
            with self.assertRaises(ValueError):
                strict_json(raw)

    def test_required_skip_cannot_be_pass(self):
        self.e['checks'][0].update(result='skipped', exit_code=None, reason='fixture prerequisite absent')
        self.assertIn('aggregate contradicts', ' '.join(self.errors()))

    def test_exit_code_cannot_be_disguised_as_pass(self):
        self.e['checks'][0]['exit_code'] = 7
        self.assertIn('contradicts exit code', ' '.join(self.errors()))

    def test_stale_digest_and_subject_rejected(self):
        self.f['evidence_digest'] = '0'*64
        self.f['checked_head'] = 'f'*40
        self.assertIn('digest mismatch', ' '.join(self.errors()))
        self.assertIn('subject does not match', ' '.join(self.errors()))

    def test_implementation_delta_requires_rerun(self):
        self.f['delta'][0].update(path='src/domain.py', classification='implementation')
        self.assertIn('rerun decision', ' '.join(self.errors()))

    def test_unreviewed_docs_and_falsely_classified_evidence_rejected(self):
        self.f['delta'][0].update(path='docs/guide.md', classification='documentation', reviewed=False)
        self.assertIn('rerun decision', ' '.join(self.errors()))
        self.f['delta'][0].update(path='src/model.py', classification='evidence')
        self.assertIn('outside example allowlist', ' '.join(self.errors()))

    def test_schema_rejects_packet_without_example_marker(self):
        import shutil
        with tempfile.TemporaryDirectory() as d:
            target = Path(d)/'examples/evidence'
            shutil.copytree(self.root/'examples/evidence', target)
            e = deepcopy(self.e)
            e['is_example'] = False
            (target/'checks.example.json').write_text(json.dumps(e), encoding='utf-8')
            self.assertIn('True was expected', ' '.join(validate(Path(d))))

    def test_schema_references_are_rejected_before_resolution(self):
        import shutil
        with tempfile.TemporaryDirectory() as d:
            target = Path(d)/'examples/evidence'
            shutil.copytree(self.root/'examples/evidence', target)
            path = target/'checks.schema.json'
            schema = strict_json(path.read_bytes())
            schema['$dynamicRef'] = 'https://example.invalid/must-not-fetch'
            path.write_text(json.dumps(schema), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'self-contained'):
                validate(Path(d))

    def test_cli_reports_malformed_schema_with_nonzero_exit(self):
        import subprocess
        import shutil
        import sys
        with tempfile.TemporaryDirectory() as d:
            target = Path(d)/'examples/evidence'
            shutil.copytree(self.root/'examples/evidence', target)
            path = target/'checks.schema.json'
            schema = strict_json(path.read_bytes())
            schema['type'] = 'invented-type'
            path.write_text(json.dumps(schema), encoding='utf-8')
            result = subprocess.run([sys.executable, str(self.root/'tools/check_examples.py'), '--root', d], capture_output=True, text=True)
            self.assertEqual(1, result.returncode)
            self.assertIn('FAIL', result.stdout)
            self.assertNotIn('Traceback', result.stderr)


if __name__ == '__main__':
    unittest.main()
