"""Verify C01 against the public fixture boundaries and disposable SQLite."""

from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from uuid import uuid4

from sqlalchemy import create_engine, event, inspect
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from guide_fixture.adapters import MemoryStore
from guide_fixture.application import cancel_and_note
from guide_fixture.domain import Request, RequestNote, RequestStatus
from guide_fixture.domain.errors import PersistenceFailure, RequestNotFound
from guide_fixture.orm import Base, RequestRow
from guide_fixture.repositories import SqlAlchemyNoteStore, SqlAlchemyRequestStore
from guide_fixture.transactions import SqliteTransaction


def injected_failure(phase):
    return OperationalError(phase, {}, OSError(f"injected {phase} failure"))


class FixtureCorrections(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory(prefix="dace-c01-")
        self.addCleanup(directory.cleanup)
        self.engine = create_engine("sqlite:///" + (Path(directory.name) / "fixture.sqlite").as_posix())
        self.addCleanup(self.engine.dispose)
        Base.metadata.create_all(self.engine)
        self.session, self.tx, self.requests, self.notes = self.compose()

    def compose(self, session_type=Session):
        session = session_type(self.engine, autobegin=False, expire_on_commit=False)
        self.addCleanup(Session.close, session)
        return session, SqliteTransaction(session), SqlAlchemyRequestStore(session), SqlAlchemyNoteStore(session)

    def assert_released(self, session, tx):
        self.assertFalse(tx.active)
        self.assertFalse(session.in_transaction())
        self.assertNotIn("fixture_read_only", session.info)
        self.assertNotIn("fixture_scope_active", session.info)
        self.assertEqual(0, self.engine.pool.checkedout())

    def test_r01_memory_and_sql_reject_duplicate_reference_but_allow_same_identity(self):
        original = Request(uuid4(), "reference")
        distinct = Request(uuid4(), "Reference")
        rejected = Request(uuid4(), original.reference)
        cancelled = replace(original, status=RequestStatus.CANCELLED)
        memory = MemoryStore(original)
        with self.tx.transaction():
            self.requests.save(original)
        for store in (memory, self.requests):
            with self.subTest(adapter=type(store).__name__):
                with self.tx.transaction():
                    store.save(distinct)
                    store.save(cancelled)
                    store.save(cancelled)
                with self.assertRaises(PersistenceFailure) as caught:
                    with self.tx.transaction():
                        store.save(rejected)
                self.assertFalse(caught.exception.outcome_unknown)
                with self.tx.transaction(read_only=True):
                    self.assertEqual(cancelled, store.load(original.uid))
                    self.assertEqual(distinct, store.load(distinct.uid))
                    with self.assertRaises(RequestNotFound):
                        store.load(rejected.uid)
        self.assertEqual(3, memory.writes)

    def test_r02_commit_uncertainty_survives_close_failure_and_both_rows_are_committed(self):
        class LoseAckAndFailClose(Session):
            def commit(self):
                super().commit()
                raise injected_failure("commit acknowledgement")

            def close(self):
                raise injected_failure("close")

        original = Request(uuid4(), "request")
        with self.tx.transaction():
            self.requests.save(original)
        session, tx, requests, notes = self.compose(LoseAckAndFailClose)
        with self.assertRaises(PersistenceFailure) as caught:
            cancel_and_note(tx, requests, notes, original.uid, "actual committed note")
        self.assertTrue(caught.exception.outcome_unknown)
        self.assertIn("commit", str(caught.exception))
        if hasattr(caught.exception, "add_note"):
            self.assertIn("close", " ".join(caught.exception.__notes__))
        self.assert_released(session, tx)
        with self.tx.transaction(read_only=True):
            self.assertEqual(RequestStatus.CANCELLED, self.requests.load(original.uid).status)
            self.assertEqual("actual committed note", self.notes.for_request(original.uid).text)

    def test_r02_rollback_failure_preserves_primary_and_discards_staged_write(self):
        class FailRollback(Session):
            def rollback(self):
                raise injected_failure("rollback")

        session, tx, requests, _ = self.compose(FailRollback)
        staged = Request(uuid4(), "staged")
        rejection = ValueError("primary rejection")
        with self.assertRaises(ValueError) as caught:
            with tx.transaction():
                requests.save(staged)
                raise rejection
        self.assertIs(rejection, caught.exception)
        self.assert_released(session, tx)
        with self.tx.transaction(read_only=True), self.assertRaises(RequestNotFound):
            self.requests.load(staged.uid)

    def test_r02_commit_success_followed_by_close_failure_is_not_an_unknown_commit(self):
        class FailClose(Session):
            def close(self):
                raise injected_failure("close")

        session, tx, requests, _ = self.compose(FailClose)
        saved = Request(uuid4(), "known committed")
        with self.assertRaises(PersistenceFailure) as caught:
            with tx.transaction():
                requests.save(saved)
        self.assertFalse(caught.exception.outcome_unknown)
        self.assertIn("commit already succeeded", str(caught.exception))
        self.assert_released(session, tx)
        with self.tx.transaction(read_only=True):
            self.assertEqual(saved, self.requests.load(saved.uid))

    def test_r02_failed_setup_discards_connection_after_pragma_took_effect(self):
        def fail_after_enable(conn, cursor, statement, *rest):
            if statement == "PRAGMA query_only=ON":
                self.assertEqual(1, conn.exec_driver_sql("PRAGMA query_only").scalar_one())
                raise injected_failure("setup")

        event.listen(self.engine, "after_cursor_execute", fail_after_enable)
        with self.assertRaisesRegex(PersistenceFailure, "setup failed") as caught:
            with self.tx.transaction(read_only=True):
                self.fail("setup failure must not enter body")
        self.assertFalse(caught.exception.outcome_unknown)
        self.assert_released(self.session, self.tx)
        with self.tx.transaction():
            self.assertEqual(0, self.session.connection().exec_driver_sql("PRAGMA query_only").scalar_one())
            self.requests.save(Request(uuid4(), "fresh write"))

    def test_r02_failed_reset_discards_connection_with_or_without_primary(self):
        def fail_reset(conn, cursor, statement, *rest):
            if statement == "PRAGMA query_only=OFF":
                raise injected_failure("reset")

        event.listen(self.engine, "before_cursor_execute", fail_reset)
        with self.assertRaisesRegex(PersistenceFailure, "read-only reset"):
            with self.tx.transaction(read_only=True):
                pass
        self.assert_released(self.session, self.tx)
        primary = RequestNotFound("primary missing request")
        with self.assertRaises(RequestNotFound) as caught:
            with self.tx.transaction(read_only=True):
                raise primary
        self.assertIs(primary, caught.exception)
        self.assert_released(self.session, self.tx)
        with self.tx.transaction():
            self.assertEqual(0, self.session.connection().exec_driver_sql("PRAGMA query_only").scalar_one())
            self.requests.save(Request(uuid4(), "writable again"))

    def test_r03_storage_does_not_add_a_length_limit_to_native_text(self):
        schema = inspect(self.engine)
        for table, field in (("request", "reference"), ("request_note", "text")):
            column = next(column for column in schema.get_columns(table) if column["name"] == field)
            self.assertIsNone(column["type"].length)
        for reference, note_text in (("r" * 80, "n" * 200), ("r" * 81, "n" * 201)):
            with self.subTest(reference_length=len(reference)):
                request = Request(uuid4(), reference)
                note = RequestNote(uuid4(), request.uid, note_text)
                with self.tx.transaction():
                    self.requests.save(request)
                    self.notes.save(note)
                with self.tx.transaction(read_only=True):
                    self.assertEqual(request, self.requests.load(request.uid))
                    self.assertEqual(note, self.notes.for_request(request.uid))
        with self.assertRaises(ValueError):
            Request(uuid4(), "  ")
        with self.assertRaises(ValueError):
            RequestNote(uuid4(), uuid4(), None)

    def test_r04_corrupt_status_is_a_safe_storage_failure_not_a_native_rejection(self):
        uid = uuid4()
        with self.engine.begin() as connection:
            connection.execute(RequestRow.__table__.insert(), {
                "uid": uid, "reference": "invalid", "status": "unexpected-private",
            })
        with self.assertRaisesRegex(PersistenceFailure, "^stored request state is invalid$") as caught:
            with self.tx.transaction(read_only=True):
                self.requests.load(uid)
        self.assertFalse(caught.exception.outcome_unknown)
        self.assertTrue(caught.exception.__suppress_context__)
        self.assert_released(self.session, self.tx)
        with self.assertRaises(ValueError):
            Request(uid, "valid ref", "invalid native status")


if __name__ == "__main__":
    unittest.main()
