import unittest
from uuid import uuid4

from guide_fixture.domain import Request, RequestStatus
from guide_fixture.domain.errors import PersistenceFailure, RequestAlreadyCollected, RequestNotFound
from guide_fixture.application import cancel, create_request
from guide_fixture.adapters import MemoryStore
from guide_fixture.bootstrap import demo


class Flow(unittest.TestCase):
    def test_invalid_state_rejected(self):
        for identity, reference, status in (("x", "r", RequestStatus.QUEUED), (7, "r", RequestStatus.QUEUED),
                                            (uuid4(), "", RequestStatus.QUEUED), (uuid4(), "r", "queued")):
            with self.subTest(identity=identity, status=status), self.assertRaises(ValueError):
                Request(identity, reference, status)

    def test_collected_rejection_preserves_stored_state(self):
        request = Request(uuid4(), "r", RequestStatus.COLLECTED)
        store = MemoryStore(request)
        with self.assertRaises(RequestAlreadyCollected):
            cancel(store, request.uid)
        self.assertEqual(RequestStatus.COLLECTED, store.load(request.uid).status)
        self.assertEqual(0, store.writes)

    def test_cancel_and_repeat_write_once(self):
        request = Request(uuid4(), "r")
        store = MemoryStore(request)
        self.assertEqual(request.uid, cancel(store, request.uid).uid)
        self.assertEqual(RequestStatus.CANCELLED, cancel(store, request.uid).status)
        self.assertEqual(1, store.writes)

    def test_adapter_failure_is_not_reported_as_success(self):
        class Unavailable(MemoryStore):
            def save(self, request):
                raise PersistenceFailure("fixture unavailable")
        request = Request(uuid4(), "r")
        store = Unavailable(request)
        with self.assertRaises(PersistenceFailure):
            cancel(store, request.uid)
        self.assertEqual(RequestStatus.QUEUED, store.load(request.uid).status)

    def test_real_bootstrap_uses_the_contract(self):
        result = demo()
        self.assertEqual(RequestStatus.CANCELLED, result.status)
        self.assertEqual(4, result.uid.version)

    def test_application_creates_independent_uuid4_before_storage(self):
        store = MemoryStore()
        first = create_request(store, "first")
        second = create_request(store, "second")
        self.assertNotEqual(first.uid, second.uid)
        self.assertEqual((4, 4), (first.uid.version, second.uid.version))
        self.assertIs(first, store.load(first.uid))

    def test_absent_request_has_domain_owned_failure(self):
        with self.assertRaises(RequestNotFound):
            MemoryStore().load(uuid4())


if __name__ == "__main__":
    unittest.main()
