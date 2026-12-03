"""Implement a deliberately small SQLite-bound transaction capability.

The application selects logical scopes; this adapter alone owns begin, commit,
rollback and close on an explicitly injected, worker-confined Session. Joined
nesting has no savepoints. This is not a reusable Unit of Work framework.
"""

from collections.abc import Iterator
from contextlib import contextmanager
from threading import get_ident

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from guide_fixture.domain.errors import (
    PersistenceFailure, ReadOnlyViolation, TransactionRollbackOnly, TransactionScopeError,
)


class SqliteTransaction:
    """Own one workflow's explicit SQLite resource and joined-scope failure state.

    The Session has autobegin disabled. Each outer scope ends and closes it; a
    later scope starts a fresh transaction after clearing ORM identity state.
    Callers may instead explicitly compose a new Session for each phase.
    """

    def __init__(self, session: Session):
        """Bind the resource to this worker without issuing database I/O.

        Args:
            session: An inactive SQLite Session constructed with autobegin=False.

        Raises:
            ValueError: The supplied session can implicitly begin or has other scope.
        """
        if session.autobegin or session.in_transaction():
            raise ValueError("supply an inactive Session with autobegin disabled")
        self._session = session
        self._owner = get_ident()
        self._depth = 0
        self._read_only = False
        self._rollback_only = False
        self._unusable = False
        session.info["fixture_owner"] = self._owner

    @property
    def active(self) -> bool:
        """Whether this adapter currently owns a logical scope on its worker."""
        return self._depth > 0

    @contextmanager
    def transaction(self, *, read_only: bool = False) -> Iterator[None]:
        """Join or begin a scope, then release outer resources on every outcome.

        Args:
            read_only: Enforce read-only operation through the guards and SQLite.
        Yields:
            None; repositories already hold the shared Session.
        Raises:
            TransactionScopeError: The worker, bind or resource is unsuitable.
            ReadOnlyViolation: A joined scope attempts to change mode.
            TransactionRollbackOnly: A caught inner failure prevents commit.
            PersistenceFailure: Storage failed; a commit exception is outcome_unknown.
        """
        if get_ident() != self._owner:
            raise TransactionScopeError("a mutable Session cannot cross workers")
        if self._unusable:
            raise TransactionScopeError("resource invalidation failed; supply a fresh Session")
        if not self.active:
            with self._outer_transaction(read_only):
                yield
            return
        if read_only != self._read_only:
            self._rollback_only = True
            raise ReadOnlyViolation("joined scopes must retain the outer mode")
        self._depth += 1
        try:
            yield
        except BaseException:
            self._rollback_only = True
            raise
        finally:
            self._depth -= 1

    @contextmanager
    def _outer_transaction(self, read_only: bool) -> Iterator[None]:
        """Own setup, one commit decision and cleanup for this outer scope."""
        if self._session.in_transaction():
            raise TransactionScopeError("a different transaction already owns the Session")
        try:
            if self._session.get_bind().dialect.name != "sqlite":
                raise TransactionScopeError("this fixture's read-only enforcement is SQLite-specific")
        except SQLAlchemyError as exc:
            raise PersistenceFailure("transaction bind lookup failed") from exc
        self._read_only, self._rollback_only = read_only, False
        connection = None
        read_mode_set = False
        committed = False
        primary = None
        try:
            try:
                self._session.info["fixture_read_only"] = read_only
                self._session.begin()
                if read_only:
                    connection = self._session.connection()
                    connection.exec_driver_sql("PRAGMA query_only=ON")
                    read_mode_set = True
            except SQLAlchemyError as exc:
                raise PersistenceFailure("transaction setup failed") from exc

            self._session.info["fixture_scope_active"] = True
            self._depth = 1
            yield
            if self._rollback_only or not self._session.is_active:
                raise TransactionRollbackOnly("joined operation must roll back")
            if not read_only:
                try:
                    self._session.commit()
                except SQLAlchemyError as exc:
                    raise PersistenceFailure(
                        "commit outcome requires reconciliation", outcome_unknown=True,
                    ) from exc
                committed = True
        except BaseException as exc:
            primary = exc
            raise
        finally:
            self._depth = 0
            self._session.info.pop("fixture_scope_active", None)
            self._session.info.pop("fixture_read_only", None)
            self._release(connection, read_mode_set, primary, committed)

    def _release(self, connection, read_mode_set, primary, committed):
        """Reset and release resources without replacing a primary outcome.

        A failed reset, rollback or close calls Session.invalidate rather than
        trusting another normal pool return. If even invalidation fails, this
        adapter refuses further scopes.
        """
        phase = "read-only reset"
        try:
            if connection is not None:
                if not read_mode_set:
                    # The setup call may have enabled the setting before failing.
                    phase = "read-only setup discard"
                    self._session.invalidate()
                    return
                connection.exec_driver_sql("PRAGMA query_only=OFF")
            phase = "rollback"
            if self._session.in_transaction():
                self._session.rollback()
            phase = "close"
            self._session.close()
        except BaseException as error:
            invalidation_failed = phase == "read-only setup discard"
            if not invalidation_failed:
                try:
                    self._session.invalidate()
                except BaseException:
                    invalidation_failed = True
            self._unusable = invalidation_failed
            detail = f"transaction cleanup failed during {phase}"
            if committed:
                detail += "; commit already succeeded"
            if invalidation_failed:
                detail += "; resource invalidation also failed"
            if primary is not None:
                # Exception notes are available on Python 3.11 and later.
                add_note = getattr(primary, "add_note", None)
                if add_note is not None:
                    add_note(detail)
            elif isinstance(error, SQLAlchemyError):
                raise PersistenceFailure(detail) from error
            else:
                raise
