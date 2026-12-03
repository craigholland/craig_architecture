"""Selected UUIDv4 and shared-transaction exercise; SQLite only, no external I/O."""

from contextlib import contextmanager
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
import sqlite3
from threading import get_ident
from typing import Callable, ContextManager, Iterator, Protocol
from uuid import UUID


def require_uid(value: UUID) -> None:
    if not isinstance(value, UUID) or value.version != 4:
        raise ValueError("record identities must be native UUIDv4 values")


@dataclass(frozen=True)
class Order:
    uid: UUID
    reference: str
    external_item_id: int
    status: str = "pending"
    revision: int = 0

    def __post_init__(self) -> None:
        require_uid(self.uid)
        if not self.reference.strip():
            raise ValueError("reference is required")
        if type(self.external_item_id) is not int:
            raise ValueError("external_item_id retains its provider integer type")
        if self.status not in {"pending", "approved"}:
            raise ValueError("invalid status")
        if type(self.revision) is not int or self.revision < 0:
            raise ValueError("invalid revision")


@dataclass(frozen=True)
class AuditEntry:
    uid: UUID
    order_uid: UUID
    message: str

    def __post_init__(self) -> None:
        require_uid(self.uid)
        require_uid(self.order_uid)
        if self.uid == self.order_uid:
            raise ValueError("an audit entry needs its own independent uid")
        if not self.message.strip():
            raise ValueError("message is required")


class ConstraintViolation(Exception):
    """A statement was rejected; the enclosing scope aborts if this escapes."""


class RevisionConflict(Exception):
    pass


class DomainRejected(Exception):
    pass


class NestedScopeError(Exception):
    pass


class CommitOutcomeUnknown(Exception):
    """Commit was attempted; cleanup cannot establish whether it took effect."""


class Orders(Protocol):
    def load(self, uid: UUID) -> Order | None: ...
    def add(self, order: Order) -> None: ...
    def approve(self, uid: UUID, expected_revision: int) -> None: ...


class Audits(Protocol):
    def load(self, uid: UUID) -> AuditEntry | None: ...
    def add(self, entry: AuditEntry) -> None: ...


class WorkScope(Protocol):
    orders: Orders
    audits: Audits


class TransactionScopes(Protocol):
    """Consumer-owned capability; composition supplies bound repositories."""

    def read_scope(self) -> ContextManager[WorkScope]: ...
    def write_scope(self) -> ContextManager[WorkScope]: ...


class Outcome(str, Enum):
    COMMITTED = "committed"
    UNCERTAIN = "uncertain"


@dataclass(frozen=True)
class WriteResult:
    outcome: Outcome
    order_uid: UUID
    audit_uid: UUID


class OrderService:
    """Owns logical atomicity and the read / callback / fresh-write sequence."""

    def __init__(self, scopes: TransactionScopes):
        self.scopes = scopes

    def create(self, order: Order, audit: AuditEntry) -> WriteResult:
        if audit.order_uid != order.uid:
            raise ValueError("audit must refer to the supplied order")
        if order.status != "pending" or order.revision != 0:
            raise DomainRejected("new orders must be pending at revision zero")
        try:
            with self.scopes.write_scope() as work:
                work.orders.add(order)
                work.audits.add(audit)
        except CommitOutcomeUnknown:
            return WriteResult(Outcome.UNCERTAIN, order.uid, audit.uid)
        return WriteResult(Outcome.COMMITTED, order.uid, audit.uid)

    def approve(
        self,
        order_uid: UUID,
        audit: AuditEntry,
        availability: Callable[[int], bool],
    ) -> WriteResult:
        if audit.order_uid != order_uid:
            raise ValueError("audit must refer to the selected order")
        with self.scopes.read_scope() as work:
            preliminary = work.orders.load(order_uid)
            if preliminary is None or preliminary.status != "pending":
                raise DomainRejected("a pending order is required")
        # The scope has ended and its connection is closed before this callback.
        if not availability(preliminary.external_item_id):
            raise DomainRejected("item was unavailable at observation time")
        try:
            with self.scopes.write_scope() as work:
                current = work.orders.load(order_uid)
                if (
                    current is None
                    or current.revision != preliminary.revision
                    or current.external_item_id != preliminary.external_item_id
                    or current.status != "pending"
                ):
                    raise RevisionConflict("order changed during availability check")
                work.orders.approve(current.uid, current.revision)
                work.audits.add(audit)
        except CommitOutcomeUnknown:
            return WriteResult(Outcome.UNCERTAIN, order_uid, audit.uid)
        return WriteResult(Outcome.COMMITTED, order_uid, audit.uid)

    def lookup(self, order_uid: UUID, audit_uid: UUID) -> tuple[Order | None, AuditEntry | None]:
        """Fresh snapshot for reconciliation; caller must compare the original intent."""
        with self.scopes.read_scope() as work:
            return work.orders.load(order_uid), work.audits.load(audit_uid)


class _SQLiteScope:
    def __init__(self, connection: sqlite3.Connection, read_only: bool):
        self._connection = connection
        self.read_only = read_only
        self.active = True
        self._thread = get_ident()
        self.orders = _SQLiteOrders(self)
        self.audits = _SQLiteAudits(self)

    def check(self, write: bool = False) -> None:
        if get_ident() != self._thread:
            raise RuntimeError("scope is worker-confined")
        if not self.active:
            raise RuntimeError("scope has ended")
        if write and self.read_only:
            raise PermissionError("read-only repository scope")

    def execute(self, sql: str, parameters: tuple = ()) -> sqlite3.Cursor:
        """Adapter-level SQL surface; read-only also enforced by SQLite itself."""
        self.check()
        return self._connection.execute(sql, parameters)

    def stage(self, sql: str, parameters: tuple) -> sqlite3.Cursor:
        self.check(write=True)
        try:
            return self.execute(sql, parameters)
        except sqlite3.IntegrityError as exc:
            raise ConstraintViolation(str(exc)) from exc


class _SQLiteOrders:
    def __init__(self, scope: _SQLiteScope):
        self._scope = scope

    def load(self, uid: UUID) -> Order | None:
        require_uid(uid)
        row = self._scope.execute(
            "SELECT uid, reference, external_item_id, status, revision FROM orders WHERE uid = ?",
            (str(uid),),
        ).fetchone()
        return None if row is None else Order(UUID(row[0]), *row[1:])

    def add(self, order: Order) -> None:
        self._scope.stage(
            "INSERT INTO orders(uid, reference, external_item_id, status, revision) VALUES (?, ?, ?, ?, ?)",
            (str(order.uid), order.reference, order.external_item_id, order.status, order.revision),
        )

    def approve(self, uid: UUID, expected_revision: int) -> None:
        require_uid(uid)
        cursor = self._scope.stage(
            "UPDATE orders SET status='approved', revision=revision+1 "
            "WHERE uid=? AND revision=? AND status='pending'",
            (str(uid), expected_revision),
        )
        if cursor.rowcount != 1:
            raise RevisionConflict("conditional approval rejected")

    def change_external_item(self, uid: UUID, external_item_id: int) -> None:
        require_uid(uid)
        if type(external_item_id) is not int:
            raise ValueError("provider item identity must be an integer")
        cursor = self._scope.stage(
            "UPDATE orders SET external_item_id=?, revision=revision+1 WHERE uid=?",
            (external_item_id, str(uid)),
        )
        if cursor.rowcount != 1:
            raise DomainRejected("order is absent")


class _SQLiteAudits:
    def __init__(self, scope: _SQLiteScope):
        self._scope = scope

    def load(self, uid: UUID) -> AuditEntry | None:
        require_uid(uid)
        row = self._scope.execute(
            "SELECT uid, order_uid, message FROM audit_entries WHERE uid=?", (str(uid),)
        ).fetchone()
        return None if row is None else AuditEntry(UUID(row[0]), UUID(row[1]), row[2])

    def add(self, entry: AuditEntry) -> None:
        self._scope.stage(
            "INSERT INTO audit_entries(uid, order_uid, message) VALUES (?, ?, ?)",
            (str(entry.uid), str(entry.order_uid), entry.message),
        )

    def replace_message(self, uid: UUID, message: str) -> None:
        require_uid(uid)
        self._scope.stage(
            "UPDATE audit_entries SET message=? WHERE uid=?", (message, str(uid))
        )


def _uuid_check(column: str) -> str:
    # Canonical UUIDv4 text at the SQLite boundary; native UUID in application code.
    return (
        f"length({column})=36 AND substr({column},9,1)='-' "
        f"AND substr({column},14,1)='-' AND substr({column},19,1)='-' "
        f"AND substr({column},24,1)='-' AND substr({column},15,1)='4' "
        f"AND substr({column},20,1) IN ('8','9','a','b') "
        f"AND length(replace({column},'-',''))=32 "
        f"AND replace({column},'-','') NOT GLOB '*[^0-9a-f]*'"
    )


def _read_authorizer(action: int, arg1, arg2, database, source) -> int:
    allowed = {
        sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION,
        sqlite3.SQLITE_RECURSIVE, sqlite3.SQLITE_TRANSACTION,
    }
    return sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY


class SQLiteStore:
    """Outer adapter: one fresh connection per scope, never a hidden ambient session."""

    def __init__(
        self,
        path: str | Path,
        *,
        commit: Callable[[sqlite3.Connection], None] | None = None,
        connect: Callable[[], sqlite3.Connection] | None = None,
    ):
        self.path = Path(path)
        self._connect = connect or (lambda: sqlite3.connect(self.path, isolation_level=None, timeout=1))
        self._commit = commit or (lambda connection: connection.commit())
        self._busy = False
        self._thread = get_ident()
        self.open_connections = 0

    def initialize(self) -> None:
        """Initial schema only; not an existing-schema migration mechanism."""
        with self.write_scope() as work:
            work.execute(
                "CREATE TABLE IF NOT EXISTS orders ("
                f"uid TEXT NOT NULL PRIMARY KEY CHECK({_uuid_check('uid')}), "
                "reference TEXT NOT NULL UNIQUE CHECK(length(trim(reference))>0), "
                "external_item_id INTEGER NOT NULL CHECK(typeof(external_item_id)='integer'), "
                "status TEXT NOT NULL CHECK(status IN ('pending','approved')), "
                "revision INTEGER NOT NULL CHECK(typeof(revision)='integer' AND revision>=0))"
            )
            work.execute(
                "CREATE TABLE IF NOT EXISTS audit_entries ("
                f"uid TEXT NOT NULL PRIMARY KEY CHECK({_uuid_check('uid')}), "
                "order_uid TEXT NOT NULL REFERENCES orders(uid), "
                "message TEXT NOT NULL CHECK(length(trim(message))>0), CHECK(uid<>order_uid))"
            )

    def read_scope(self) -> ContextManager[_SQLiteScope]:
        return self._scope(read_only=True)

    def write_scope(self) -> ContextManager[_SQLiteScope]:
        return self._scope(read_only=False)

    @contextmanager
    def _scope(self, read_only: bool) -> Iterator[_SQLiteScope]:
        if get_ident() != self._thread:
            raise RuntimeError("store is worker-confined; compose another store for another worker")
        if self._busy:
            raise NestedScopeError("all nested scopes, including mixed read/write modes, are prohibited")
        self._busy = True
        connection = None
        work = None
        try:
            connection = self._connect()
            self.open_connections += 1
            connection.execute("PRAGMA foreign_keys=ON")
            if read_only:
                connection.execute("PRAGMA query_only=ON")
                connection.set_authorizer(_read_authorizer)
            connection.execute("BEGIN" if read_only else "BEGIN IMMEDIATE")
            work = _SQLiteScope(connection, read_only)
            try:
                yield work
            except BaseException:
                connection.rollback()
                raise
            else:
                if read_only:
                    connection.rollback()
                else:
                    try:
                        self._commit(connection)
                    except Exception as exc:
                        # Closing/rolling back cannot reverse a commit already accepted.
                        try:
                            connection.rollback()
                        except sqlite3.Error as rollback_error:
                            exc.add_note(f"cleanup rollback also failed: {rollback_error}")
                        raise CommitOutcomeUnknown("commit acknowledgement unavailable; reconcile by supplied uids") from exc
        finally:
            if work is not None:
                work.active = False
            try:
                if connection is not None:
                    connection.close()
            finally:
                if connection is not None:
                    self.open_connections -= 1
                self._busy = False
