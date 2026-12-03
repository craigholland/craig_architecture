import unittest
from unittest.mock import patch
from importlib import reload
from guide_fixture.domain import Request
from guide_fixture.application import cancel
from guide_fixture.adapters import MemoryStore
from guide_fixture.bootstrap import demo


class Flow(unittest.TestCase):
    def test_invalid_state_rejected(self):
        for identity, status in (("x", "unknown"), ("", "queued"), (7, "queued"), ("x", [])):
            with self.subTest(identity=identity, status=status), self.assertRaises(ValueError):
                Request(identity, status)

    def test_collected_rejection_preserves_stored_state(self):
        store = MemoryStore(Request("x", "collected"))
        with self.assertRaises(ValueError):
            cancel(store, "x")
        self.assertEqual("collected", store.load("x").status)
        self.assertEqual(0, store.writes)

    def test_cancel_and_repeat_write_once(self):
        store = MemoryStore(Request("x"))
        self.assertEqual("cancelled", cancel(store, "x").status)
        self.assertEqual("cancelled", cancel(store, "x").status)
        self.assertEqual(1, store.writes)

    def test_adapter_failure_is_not_reported_as_success(self):
        class Unavailable(MemoryStore):
            def save(self, request):
                raise OSError("fixture unavailable")
        store = Unavailable(Request("x"))
        with self.assertRaises(OSError):
            cancel(store, "x")
        self.assertEqual("queued", store.load("x").status)

    def test_real_bootstrap_uses_the_contract(self):
        self.assertEqual("cancelled", demo().status)

    def test_metadata_import_does_not_create_engine(self):
        with patch("sqlalchemy.create_engine", side_effect=AssertionError("import opened engine")):
            from guide_fixture import orm
            reload(orm)
            self.assertEqual({"request"}, set(orm.Base.metadata.tables))


if __name__ == "__main__":
    unittest.main()
