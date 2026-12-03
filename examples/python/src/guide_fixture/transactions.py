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
        session.info["fixture_owner"] = self._owner

    @property
    def active(self) -> bool:
        """Whether this adapter currently owns a logical scope on its worker."""
        return self._depth > 0

    @contextmanager
    def transaction(self, *, read_only: bool = False) -> Iterator[None]:
        """Join or begin a scope, then release outer resources on every outcome.

        Args:
            read_only: Enforce no writes through repository guards and SQLite itself.

        Yields:
            None; repositories already hold the explicitly injected shared Session.

        Raises:
            TransactionScopeError: Wrong worker, unsupported engine or external scope.
            ReadOnlyViolation: A joined scope attempts to change the read-only mode.
            TransactionRollbackOnly: A caught inner failure prevents outer commit.
            PersistenceFailure: Storage failed; a commit exception is outcome_unknown.
        """
        if get_ident() != self._owner:
            raise TransactionScopeError("a mutable Session cannot cross workers")
        outer = self._depth == 0
        if not outer and read_only != self._read_only:
            self._rollback_only = True
            raise ReadOnlyViolation("joined scopes must retain the outer mode")
        connection = None
        if outer:
            if self._session.in_transaction():
                raise TransactionScopeError("a different transaction already owns the Session")
            if self._session.get_bind().dialect.name != "sqlite":
                raise TransactionScopeError("this fixture's read-only enforcement is SQLite-specific")
            self._read_only, self._rollback_only = read_only, False
            self._session.info["fixture_read_only"] = read_only
            try:
                self._session.begin()
                if read_only:
                    connection = self._session.connection()
                    connection.exec_driver_sql("PRAGMA query_only=ON")
            except SQLAlchemyError as exc:
                if connection is not None:
                    connection.invalidate()
                self._session.close()
                self._session.info.pop("fixture_read_only", None)
                raise PersistenceFailure("transaction setup failed") from exc
            self._session.info["fixture_scope_active"] = True
        self._depth += 1
        failed = False
        try:
            yield
        except BaseException:
            failed = self._rollback_only = True
            raise
        finally:
            self._depth -= 1
            if outer:
                try:
                    # query_only is connection-local. Reset before releasing the
                    # connection; if reset fails, discard it rather than pool it.
                    if connection is not None:
                        try:
                            connection.exec_driver_sql("PRAGMA query_only=OFF")
                        except SQLAlchemyError:
                            connection.invalidate()
                            raise PersistenceFailure("read-only resource cleanup failed") from None
                    if failed:
                        self._session.rollback()
                    elif self._rollback_only or not self._session.is_active:
                        self._session.rollback()
                        raise TransactionRollbackOnly("joined operation must roll back")
                    elif read_only:
                        self._session.rollback()
                    else:
                        try:
                            self._session.commit()
                        except SQLAlchemyError as exc:
                            # Even a later rollback/close cannot prove that a
                            # previous commit did not reach the database.
                            raise PersistenceFailure("commit outcome requires reconciliation", outcome_unknown=True) from exc
                except SQLAlchemyError as exc:
                    raise PersistenceFailure("transaction completion failed") from exc
                finally:
                    try:
                        self._session.close()
                    finally:
                        self._session.info.pop("fixture_read_only", None)
                        self._session.info.pop("fixture_scope_active", None)
