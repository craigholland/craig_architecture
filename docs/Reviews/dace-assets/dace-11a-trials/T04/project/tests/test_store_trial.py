from dataclasses import replace
from pathlib import Path
import sqlite3
import tempfile
import threading
import unittest
from uuid import UUID, uuid1, uuid4

from store_trial import (
    AuditEntry, ConstraintViolation, DomainRejected, NestedScopeError, Order,
    OrderService, Outcome, RevisionConflict, SQLiteStore,
)


class StoreTrialTests(unittest.TestCase):
    def setUp(self):
        # All runtime database files are confined to this capsule's project directory.
        self.directory = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent.parent)
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "trial.sqlite"
        self.store = SQLiteStore(self.path)
        self.store.initialize()
        self.service = OrderService(self.store)

    def records(self, reference="ORDER-1", item=314):
        order = Order(uuid4(), reference, item)
        return order, AuditEntry(uuid4(), order.uid, "created")

    def seeded(self):
        order, audit = self.records()
        self.assertEqual(self.service.create(order, audit).outcome, Outcome.COMMITTED)
        return order, audit

    def test_caller_identity_native_round_trip_and_reopen(self):
        order, audit = self.seeded()
        self.assertNotEqual(order.uid, audit.uid)
        self.assertEqual(order.uid.version, 4)
        self.assertEqual(audit.uid.version, 4)
        reopened = SQLiteStore(self.path)
        reopened.initialize()
        restored_order, restored_audit = OrderService(reopened).lookup(order.uid, audit.uid)
        self.assertEqual((restored_order, restored_audit), (order, audit))
        self.assertIsInstance(restored_order.uid, UUID)
        self.assertIsInstance(restored_audit.order_uid, UUID)
        self.assertIs(type(restored_order.external_item_id), int)
        self.assertEqual(self.store.open_connections, 0)

    def test_invalid_identity_and_shared_relationship_identity_rejected(self):
        for invalid in (str(uuid4()), uuid1(), 123):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                Order(invalid, "bad", 1)
        order, _ = self.records()
        with self.assertRaises(ValueError):
            AuditEntry(order.uid, order.uid, "same identity")

    def test_actual_schema_has_only_uid_primary_keys_and_no_identity_defaults(self):
        with self.store.read_scope() as work:
            # Read PRAGMAs are intentionally not admitted by the read authorizer.
            schema = work.execute("SELECT name, sql FROM sqlite_master WHERE type='table'").fetchall()
        self.assertEqual({row[0] for row in schema}, {"orders", "audit_entries"})
        with self.store.write_scope() as work:
            for table in ("orders", "audit_entries"):
                columns = work.execute(f"PRAGMA table_info({table})").fetchall()
                self.assertEqual([row[1] for row in columns if row[5]], ["uid"])
                uid = next(row for row in columns if row[1] == "uid")
                self.assertEqual(uid[2], "TEXT")
                self.assertIsNone(uid[4])
        for invalid in (None, "42", str(uuid1()), "g" * 36):
            with self.subTest(invalid=invalid), self.assertRaises(sqlite3.IntegrityError):
                with self.store.write_scope() as work:
                    work.execute(
                        "INSERT INTO orders(uid, reference, external_item_id, status, revision) VALUES (?, ?, 1, 'pending', 0)",
                        (invalid, "invalid-key"),
                    )

    def test_second_repository_failure_rolls_back_first_insert(self):
        old_order, old_audit = self.seeded()
        order, _ = self.records("ORDER-2")
        duplicate = AuditEntry(old_audit.uid, order.uid, "will fail uniqueness")
        with self.assertRaises(ConstraintViolation):
            self.service.create(order, duplicate)
        self.assertEqual(self.service.lookup(order.uid, uuid4()), (None, None))
        self.assertEqual(self.service.lookup(old_order.uid, old_audit.uid), (old_order, old_audit))
        self.assertEqual(self.store.open_connections, 0)

    def test_foreign_key_natural_uniqueness_and_duplicate_intent_rejected(self):
        order, audit = self.seeded()
        for attempted_order, attempted_audit in (
            (order, audit),
            (replace(order, reference="changed-intent"), audit),
            self.records(order.reference),
        ):
            with self.subTest(order=attempted_order), self.assertRaises(ConstraintViolation):
                self.service.create(attempted_order, attempted_audit)
        with self.assertRaises(ConstraintViolation):
            with self.store.write_scope() as work:
                work.audits.add(AuditEntry(uuid4(), uuid4(), "orphan"))
        self.assertEqual(self.service.lookup(order.uid, audit.uid), (order, audit))

    def test_updates_preserve_record_and_relationship_uids(self):
        order, audit = self.seeded()
        with self.store.write_scope() as work:
            work.orders.change_external_item(order.uid, 999)
            work.audits.replace_message(audit.uid, "clarified metadata")
        changed_order, changed_audit = self.service.lookup(order.uid, audit.uid)
        self.assertEqual(changed_order.uid, order.uid)
        self.assertEqual(changed_order.revision, 1)
        self.assertEqual(changed_order.external_item_id, 999)
        self.assertEqual(changed_audit, replace(audit, message="clarified metadata"))

    def test_callback_runs_after_read_release_and_guarded_write_succeeds(self):
        order, _ = self.seeded()
        audit = AuditEntry(uuid4(), order.uid, "approved")
        observations = []

        def available(external_item_id):
            self.assertEqual(self.store.open_connections, 0)
            # This scope would be rejected as nested if the preliminary scope survived.
            with self.store.read_scope() as work:
                observations.append(work.orders.load(order.uid))
            self.assertEqual(external_item_id, 314)
            return True

        result = self.service.approve(order.uid, audit, available)
        self.assertEqual(result.outcome, Outcome.COMMITTED)
        self.assertEqual(observations, [order])
        self.assertEqual(self.service.lookup(order.uid, audit.uid), (replace(order, status="approved", revision=1), audit))

    def test_fresh_reload_rejects_intervening_writer(self):
        order, _ = self.seeded()
        audit = AuditEntry(uuid4(), order.uid, "stale approval")

        def concurrent_change(external_item_id):
            other_worker_store = SQLiteStore(self.path)
            with other_worker_store.write_scope() as work:
                work.orders.change_external_item(order.uid, 2718)
            return True

        with self.assertRaises(RevisionConflict):
            self.service.approve(order.uid, audit, concurrent_change)
        current, absent = self.service.lookup(order.uid, audit.uid)
        self.assertEqual(current, replace(order, external_item_id=2718, revision=1))
        self.assertIsNone(absent)
        self.assertEqual(self.store.open_connections, 0)

    def test_conditional_sql_rejects_stale_revision(self):
        order, _ = self.seeded()
        with self.assertRaises(RevisionConflict):
            with self.store.write_scope() as work:
                work.orders.change_external_item(order.uid, 8)
                work.orders.approve(order.uid, expected_revision=0)
        with self.store.read_scope() as work:
            self.assertEqual(work.orders.load(order.uid), order)

    def test_unavailable_and_callback_failure_do_not_write_or_leak(self):
        order, _ = self.seeded()
        audit = AuditEntry(uuid4(), order.uid, "never written")
        with self.assertRaises(DomainRejected):
            self.service.approve(order.uid, audit, lambda item: False)

        def unavailable_provider(item):
            self.assertEqual(self.store.open_connections, 0)
            raise TimeoutError("provider unavailable")

        with self.assertRaises(TimeoutError):
            self.service.approve(order.uid, audit, unavailable_provider)
        self.assertEqual(self.service.lookup(order.uid, audit.uid), (order, None))
        self.assertEqual(self.store.open_connections, 0)

    def test_failed_approval_audit_rolls_back_status_change(self):
        order, existing_audit = self.seeded()
        with self.assertRaises(ConstraintViolation):
            self.service.approve(order.uid, existing_audit, lambda item: True)
        self.assertEqual(self.service.lookup(order.uid, existing_audit.uid), (order, existing_audit))

    def test_read_only_repository_and_direct_sql_enforced_without_mode_leak(self):
        order, audit = self.records()
        with self.store.read_scope() as work:
            with self.assertRaises(PermissionError):
                work.orders.add(order)
            with self.assertRaises(sqlite3.DatabaseError):
                work.execute("INSERT INTO orders VALUES (?, ?, ?, 'pending', 0)", (str(order.uid), order.reference, 314))
            with self.assertRaises(sqlite3.DatabaseError):
                work.execute("PRAGMA query_only=OFF")
        self.assertEqual(self.service.create(order, audit).outcome, Outcome.COMMITTED)
        with self.assertRaises(RuntimeError):
            work.orders.load(order.uid)
        with self.assertRaises(sqlite3.ProgrammingError):
            work._connection.execute("SELECT 1")

    def test_all_nested_scope_modes_are_prohibited(self):
        for outer in (self.store.read_scope, self.store.write_scope):
            for inner in (self.store.read_scope, self.store.write_scope):
                with self.subTest(outer=outer, inner=inner):
                    with outer():
                        with self.assertRaises(NestedScopeError):
                            with inner():
                                self.fail("nested scope opened")
        self.assertEqual(self.store.open_connections, 0)

    def test_setup_failure_closes_connection_and_releases_scope(self):
        connections = []

        class BrokenBegin(sqlite3.Connection):
            def execute(self, sql, parameters=()):
                if sql.startswith("BEGIN"):
                    raise sqlite3.OperationalError("injected BEGIN failure")
                return super().execute(sql, parameters)

        def connect():
            connection = sqlite3.connect(self.path, isolation_level=None, factory=BrokenBegin)
            connections.append(connection)
            return connection

        broken = SQLiteStore(self.path, connect=connect)
        for _ in range(2):
            with self.assertRaises(sqlite3.OperationalError):
                with broken.write_scope():
                    self.fail("scope entered despite failed setup")
            self.assertEqual(broken.open_connections, 0)
        for connection in connections:
            with self.assertRaises(sqlite3.ProgrammingError):
                connection.execute("SELECT 1")

    def test_worker_confinement(self):
        errors = []

        def other_worker():
            try:
                with self.store.read_scope():
                    pass
            except RuntimeError as exc:
                errors.append(str(exc))

        thread = threading.Thread(target=other_worker)
        thread.start()
        thread.join()
        self.assertEqual(len(errors), 1)
        self.assertIn("worker-confined", errors[0])

    def test_lost_acknowledgement_stays_uncertain_until_fresh_lookup(self):
        order, audit = self.records()
        attempts = []

        def commit_then_lose_ack(connection):
            connection.commit()
            attempts.append("accepted then acknowledgement lost")
            raise OSError("simulated lost commit acknowledgement")

        uncertain_store = SQLiteStore(self.path, commit=commit_then_lose_ack)
        result = OrderService(uncertain_store).create(order, audit)
        self.assertEqual(result.outcome, Outcome.UNCERTAIN)
        self.assertEqual((result.order_uid, result.audit_uid), (order.uid, audit.uid))
        self.assertEqual(attempts, ["accepted then acknowledgement lost"])
        self.assertEqual(uncertain_store.open_connections, 0)
        self.assertEqual(self.service.lookup(order.uid, audit.uid), (order, audit))

    def test_unacknowledged_commit_can_also_leave_both_rows_absent(self):
        order, audit = self.records()

        def lose_ack_before_commit(connection):
            raise OSError("simulated commit-call failure without acceptance evidence")

        uncertain_store = SQLiteStore(self.path, commit=lose_ack_before_commit)
        result = OrderService(uncertain_store).create(order, audit)
        self.assertEqual(result.outcome, Outcome.UNCERTAIN)
        self.assertEqual(self.service.lookup(order.uid, audit.uid), (None, None))
        self.assertEqual(uncertain_store.open_connections, 0)


if __name__ == "__main__":
    unittest.main()
