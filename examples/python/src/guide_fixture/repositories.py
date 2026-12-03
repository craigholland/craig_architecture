"""Map explicitly supplied SQLAlchemy session state to native request capabilities.

These two repositories share a caller's injected Session and never commit it.
Flush exposes local integrity errors without claiming committed success.
"""

from threading import get_ident
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from guide_fixture.domain import Request, RequestNote, RequestStatus
from guide_fixture.domain.errors import (
    PersistenceFailure, ReadOnlyViolation, RequestNotFound, TransactionScopeError,
)
from guide_fixture.orm import RequestNoteRow, RequestRow


def _check_scope(session: Session, *, write: bool = False) -> None:
    """Check the supplied handle; never discover a session through ambient state.

    Args:
        session: Explicitly injected resource shared by this operation.
        write: Whether the capability will stage a mutation.

    Raises:
        TransactionScopeError: The caller has no owned active transaction.
        ReadOnlyViolation: A write is requested in a read-only operation.
    """
    if (session.info.get("fixture_owner") != get_ident()
            or not session.info.get("fixture_scope_active") or not session.in_transaction()):
        raise TransactionScopeError("an explicit owning-worker scope is required")
    if write and session.info.get("fixture_read_only"):
        raise ReadOnlyViolation("this transaction is read-only")


class SqlAlchemyRequestStore:
    """Implement RequestStore with native mapping and no independent commit."""

    def __init__(self, session: Session):
        """Retain the explicitly supplied session without opening a transaction.

        Args:
            session: Same resource injected into the workflow's transaction adapter.
        """
        self._session = session

    def load(self, uid: UUID) -> Request:
        """Load a native request, with no lazy/session-bound ORM result escaping.

        Args:
            uid: Permanent request identity.

        Returns:
            Framework-independent state with the stored uid unchanged.

        Raises:
            RequestNotFound: No matching request exists.
            PersistenceFailure: The read failed or stored request state is invalid.
            TransactionScopeError: No owning-worker transaction is active.
        """
        _check_scope(self._session)
        try:
            row = self._session.get(RequestRow, uid)
        except SQLAlchemyError as exc:
            raise PersistenceFailure("request read failed") from exc
        if row is None:
            raise RequestNotFound("request not found")
        try:
            return Request(row.uid, row.reference, RequestStatus(row.status))
        except ValueError:
            raise PersistenceFailure("stored request state is invalid") from None

    def save(self, request: Request) -> None:
        """Stage create/update with supplied identity; flush is not a commit.

        Args:
            request: Valid native request to map.

        Raises:
            PersistenceFailure: A database or business-reference constraint failed.
            ReadOnlyViolation: The operation is read-only.
            TransactionScopeError: The supplied resource lacks a valid scope.
        """
        _check_scope(self._session, write=True)
        try:
            row = self._session.get(RequestRow, request.uid)
            if row is None:
                row = RequestRow(uid=request.uid)
                self._session.add(row)
            row.reference, row.status = request.reference, request.status.value
            self._session.flush()
        except SQLAlchemyError as exc:
            raise PersistenceFailure("request write failed") from exc


class SqlAlchemyNoteStore:
    """Implement independently identified one-to-one note storage on the same session."""

    def __init__(self, session: Session):
        """Retain the workflow's explicit resource, without hidden acquisition.

        Args:
            session: Shared with the request repository and transaction adapter.
        """
        self._session = session

    def for_request(self, request_uid: UUID) -> RequestNote | None:
        """Find a note through its separately unique foreign reference.

        Args:
            request_uid: Native parent UUID.

        Returns:
            Native note with its own stored uid, or None when absent.

        Raises:
            PersistenceFailure: Database lookup failed.
            TransactionScopeError: The resource lacks an active owned scope.
        """
        _check_scope(self._session)
        try:
            row = self._session.scalar(select(RequestNoteRow).where(RequestNoteRow.request_uid == request_uid))
            return None if row is None else RequestNote(row.uid, row.request_uid, row.text)
        except SQLAlchemyError as exc:
            raise PersistenceFailure("note read failed") from exc

    def save(self, note: RequestNote) -> None:
        """Stage note metadata while retaining its independent uid and foreign key.

        Args:
            note: Native note to create/update; uniqueness is not primary identity.

        Raises:
            PersistenceFailure: Operational or relationship integrity failed.
            ValueError: An update attempts to change the note's parent identity.
            ReadOnlyViolation: This is a read-only operation.
            TransactionScopeError: No owned active scope is supplied.
        """
        _check_scope(self._session, write=True)
        try:
            row = self._session.get(RequestNoteRow, note.uid)
            if row is None:
                row = RequestNoteRow(uid=note.uid, request_uid=note.request_uid)
                self._session.add(row)
            elif row.request_uid != note.request_uid:
                raise ValueError("note parent identity cannot be replaced")
            row.text = note.text
            self._session.flush()
        except SQLAlchemyError as exc:
            raise PersistenceFailure("note write failed") from exc
