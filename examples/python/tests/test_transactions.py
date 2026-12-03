"""Exercise actual temporary SQLite boundaries; no production concurrency claim."""

from dataclasses import replace
from threading import Thread
import unittest
from uuid import UUID, uuid4

from sqlalchemy import create_engine, event, inspect, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from guide_fixture.application import cancel, cancel_and_note, create_request
from guide_fixture.domain import RequestNote, RequestStatus
from guide_fixture.domain.errors import (
    PersistenceFailure, ReadOnlyViolation, RequestAlreadyCollected, RequestNotFound,
    TransactionRollbackOnly, TransactionScopeError,
)
from guide_fixture.orm import Base, RequestNoteRow, RequestRow
from guide_fixture.repositories import SqlAlchemyNoteStore, SqlAlchemyRequestStore
from guide_fixture.transactions import SqliteTransaction


class Transactions(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine("sqlite://", poolclass=StaticPool)
        event.listen(self.engine, "connect", lambda connection, record: connection.execute("PRAGMA foreign_keys=ON"))
        Base.metadata.create_all(self.engine)
        self.checked_out = 0
        event.listen(self.engine, "checkout", self.checkout)
        event.listen(self.engine, "checkin", self.checkin)
        self.session = Session(self.engine, autobegin=False, expire_on_commit=False)
        self.tx = SqliteTransaction(self.session)
        self.requests = SqlAlchemyRequestStore(self.session)
        self.notes = SqlAlchemyNoteStore(self.session)
        with self.tx.transaction():
            self.request = create_request(self.requests, "request-ref")

    def checkout(self, connection, record, proxy):
        self.checked_out += 1

    def checkin(self, connection, record):
        self.checked_out -= 1

    def tearDown(self):
        self.session.close()
        self.assertEqual(0, self.checked_out)
        self.engine.dispose()

    def test_schema_uses_uuid_uid_and_separate_business_and_relationship_uniqueness(self):
        for table in (RequestRow.__table__, RequestNoteRow.__table__):
            self.assertEqual(["uid"], [c.name for c in table.primary_key])
            self.assertEqual(UUID, table.c.uid.type.python_type)
            self.assertIsNone(table.c.uid.default)
            self.assertIsNone(table.c.uid.server_default)
        self.assertEqual(UUID, RequestNoteRow.__table__.c.request_uid.type.python_type)
        info = inspect(self.engine)
        self.assertEqual(["uid"], info.get_pk_constraint("request_note")["constrained_columns"])
        self.assertIn(["request_uid"], [u["column_names"] for u in info.get_unique_constraints("request_note")])
        self.assertIn(["reference"], [u["column_names"] for u in info.get_unique_constraints("request")])

    def test_atomic_success_repeat_and_metadata_replacement_preserve_both_uuid_identities(self):
        first = cancel_and_note(self.tx, self.requests, self.notes, self.request.uid, "first")
        second = cancel_and_note(self.tx, self.requests, self.notes, self.request.uid, "updated")
        self.assertEqual(4, first.uid.version)
        self.assertNotEqual(self.request.uid, first.uid)
        self.assertEqual(first.uid, second.uid)
        self.assertEqual(self.request.uid, second.request_uid)
        with self.tx.transaction(read_only=True):
            self.assertEqual(RequestStatus.CANCELLED, self.requests.load(self.request.uid).status)
            self.assertEqual(second, self.notes.for_request(self.request.uid))
        self.assertFalse(self.session.in_transaction())
        self.assertEqual(0, len(self.session.identity_map))

    def test_late_failure_rolls_back_both_repositories(self):
        actual = self.notes
        class FailingNoteStore:
            def for_request(self, uid):
                return actual.for_request(uid)
            def save(self, note):
                actual.save(note)
                raise PersistenceFailure("failure after note was flushed")
        with self.assertRaises(PersistenceFailure):
            cancel_and_note(self.tx, self.requests, FailingNoteStore(), self.request.uid, "not committed")
        with self.tx.transaction(read_only=True):
            self.assertEqual(RequestStatus.QUEUED, self.requests.load(self.request.uid).status)
            self.assertIsNone(self.notes.for_request(self.request.uid))

    def test_caught_joined_failure_poison_is_not_cleared(self):
        with self.assertRaises(TransactionRollbackOnly):
            with self.tx.transaction():
                cancel(self.requests, self.request.uid)
                try:
                    with self.tx.transaction():
                        self.notes.save(RequestNote(uuid4(), self.request.uid, "pending"))
                        raise ValueError("inner failure")
                except ValueError:
                    pass
        with self.tx.transaction(read_only=True):
            self.assertEqual(RequestStatus.QUEUED, self.requests.load(self.request.uid).status)
            self.assertIsNone(self.notes.for_request(self.request.uid))

    def test_read_only_prevents_repository_and_direct_sql_writes_then_releases_mode(self):
        with self.tx.transaction(read_only=True):
            with self.assertRaises(ReadOnlyViolation):
                self.requests.save(replace(self.request, status=RequestStatus.CANCELLED))
            with self.assertRaises(OperationalError):
                self.session.execute(text("UPDATE request SET status='cancelled'"))
        with self.tx.transaction():
            self.assertEqual(RequestStatus.CANCELLED, cancel(self.requests, self.request.uid).status)
        self.assertEqual(0, self.checked_out)

    def test_incompatible_joined_mode_poison_is_not_ignored(self):
        with self.assertRaises(TransactionRollbackOnly):
            with self.tx.transaction(read_only=True):
                try:
                    with self.tx.transaction():
                        pass
                except ReadOnlyViolation:
                    pass

    def test_scope_required_and_autobegin_cannot_hide_read_transaction(self):
        with self.assertRaises(TransactionScopeError):
            self.requests.load(self.request.uid)
        with self.session.begin():
            with self.assertRaises(TransactionScopeError):
                self.requests.load(self.request.uid)
        with self.assertRaises(ValueError):
            SqliteTransaction(Session(self.engine))

    def test_worker_guard_rejects_before_any_cross_thread_database_use(self):
        errors = []
        def wrong_worker():
            try:
                with self.tx.transaction():
                    pass
            except TransactionScopeError as exc:
                errors.append(exc)
        thread = Thread(target=wrong_worker)
        thread.start()
        thread.join()
        self.assertEqual(1, len(errors))
        self.assertEqual(0, self.checked_out)

    def test_read_resources_end_before_external_wait_then_fresh_state_is_revalidated(self):
        with self.tx.transaction(read_only=True):
            preliminary = self.requests.load(self.request.uid)
            old_transaction = self.session.get_transaction()
        self.assertFalse(self.tx.active)
        self.assertFalse(self.session.in_transaction())
        self.assertEqual(0, self.checked_out)
        other = Session(self.engine, autobegin=False, expire_on_commit=False)
        with SqliteTransaction(other).transaction():
            SqlAlchemyRequestStore(other).save(replace(preliminary, status=RequestStatus.COLLECTED))
        with self.assertRaises(RequestAlreadyCollected):
            with self.tx.transaction():
                self.assertIsNot(old_transaction, self.session.get_transaction())
                cancel(self.requests, preliminary.uid)

    def test_commit_acknowledgement_failure_can_leave_real_committed_data(self):
        class CommitThenLoseAck(Session):
            def commit(self):
                super().commit()
                raise OperationalError("COMMIT", {}, RuntimeError("acknowledgement lost"))
        session = CommitThenLoseAck(self.engine, autobegin=False, expire_on_commit=False)
        with self.assertRaises(PersistenceFailure) as caught:
            with SqliteTransaction(session).transaction():
                created = create_request(SqlAlchemyRequestStore(session), "unknown-outcome-ref")
        self.assertTrue(caught.exception.outcome_unknown)
        with self.tx.transaction(read_only=True):
            self.assertEqual(created.uid, self.requests.load(created.uid).uid)

    def test_natural_key_foreign_key_and_one_to_one_violations_roll_back(self):
        with self.assertRaises(PersistenceFailure):
            with self.tx.transaction():
                create_request(self.requests, self.request.reference)
        with self.assertRaises(PersistenceFailure):
            with self.tx.transaction():
                self.notes.save(RequestNote(uuid4(), uuid4(), "orphan"))
        first = cancel_and_note(self.tx, self.requests, self.notes, self.request.uid, "retained")
        with self.assertRaises(PersistenceFailure):
            with self.tx.transaction():
                self.notes.save(RequestNote(uuid4(), self.request.uid, "duplicate association"))
        with self.tx.transaction(read_only=True):
            self.assertEqual(first.uid, self.notes.for_request(self.request.uid).uid)
            with self.assertRaises(RequestNotFound):
                self.requests.load(uuid4())


if __name__ == "__main__":
    unittest.main()
