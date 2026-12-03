"""Own the request use cases' narrow storage contracts, not a generic repository."""

from typing import Protocol
from uuid import UUID

from guide_fixture.domain import Request, RequestNote


class RequestStore(Protocol):
    """Load/store native requests under a caller-owned operation boundary.

    Implementations preserve supplied UUIDs and do not commit shared work. ORM
    implementations require an explicit active scope and return detached native
    values. All implementations reject a reference held by a different uid;
    writing the same uid retains identity. Memory storage provides no shared
    transaction across repositories.
    """

    def load(self, uid: UUID) -> Request:
        """Return the request identified by uid, without generating identity.

        Args:
            uid: The application's request identity, not an external provider ID.

        Returns:
            Current native request within the implementation's declared scope.

        Raises:
            RequestNotFound: No request has this uid.
            PersistenceFailure: Storage failed or stored request state is invalid.
            TransactionScopeError: A transaction-bound adapter has no valid scope.
        """
        ...

    def save(self, request: Request) -> None:
        """Stage creation/update, retaining request.uid and never committing.

        Args:
            request: Valid native request; a business reference is separately unique.

        Returns:
            None; staged work is committed only by the operation's transaction owner.

        Raises:
            PersistenceFailure: Storage or a uniqueness/integrity constraint failed.
            TransactionScopeError: A transaction-bound adapter lacks its active scope.
            ReadOnlyViolation: Writes are forbidden in the selected scope.
        """
        ...


class NoteStore(Protocol):
    """Own one-to-one note lookup and identity-preserving replacement semantics."""

    def for_request(self, request_uid: UUID) -> RequestNote | None:
        """Find the note for a request, without substituting its parent identity.

        Args:
            request_uid: UUID foreign reference whose uniqueness is enforced separately.

        Returns:
            Existing native note, or None when absent.

        Raises:
            PersistenceFailure: Operational storage failed.
            TransactionScopeError: The bound transaction is absent.
        """
        ...

    def save(self, note: RequestNote) -> None:
        """Stage a note by its own uid, preserving identity during updates.

        Args:
            note: Native note with independent uid and request_uid.

        Returns:
            None; staging does not report committed success.

        Raises:
            PersistenceFailure: Storage, foreign-key or one-to-one uniqueness failed.
            ValueError: An existing note is supplied with a different parent uid.
            ReadOnlyViolation: Writes are forbidden in the selected scope.
            TransactionScopeError: The bound transaction is absent.
        """
        ...
