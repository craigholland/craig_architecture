"""Provide a local memory adapter; it promises no multi-repository atomicity."""

from uuid import UUID

from guide_fixture.domain import Request
from guide_fixture.domain.errors import PersistenceFailure, RequestNotFound


class MemoryStore:
    """Implement RequestStore structurally, retaining native identities and values."""

    def __init__(self, initial: Request | None = None):
        """Start an isolated dictionary without I/O or framework construction.

        Args:
            initial: Optional initial native state; its uid is retained.
        """
        self.rows = {} if initial is None else {initial.uid: initial}
        self.writes = 0

    def load(self, uid: UUID) -> Request:
        """Return current local state, raising RequestNotFound for an absent uid.

        Args:
            uid: Native UUID lookup key.

        Returns:
            Immutable native request in this process-local adapter.
        """
        try:
            return self.rows[uid]
        except KeyError as exc:
            raise RequestNotFound("request not found") from exc

    def save(self, request: Request) -> None:
        """Retain the supplied uid and count a local write, without committing I/O.

        Args:
            request: Native request to create or replace in this isolated dictionary.
        Raises:
            PersistenceFailure: A different uid already holds the business reference.
        """
        if any(row.uid != request.uid and row.reference == request.reference for row in self.rows.values()):
            raise PersistenceFailure("request business reference must be unique")
        self.rows[request.uid] = request
        self.writes += 1
