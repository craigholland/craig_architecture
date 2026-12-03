"""Own native request meaning and identity, independently of ORM/service models."""

from dataclasses import dataclass, replace
from enum import Enum
from uuid import UUID

from guide_fixture.domain.errors import RequestAlreadyCollected


class RequestStatus(Enum):
    """Accepted request states; spelling in storage is an adapter concern."""

    QUEUED = "queued"
    CANCELLED = "cancelled"
    COLLECTED = "collected"


@dataclass(frozen=True)
class Request:
    """A continuing request with a separate natural business reference.

    Attributes:
        uid: Permanent UUID supplied by application creation or rehydration.
        reference: Business reference, uniquely constrained independently of uid.
        status: State controlling cancellation eligibility.
    """

    uid: UUID
    reference: str
    status: RequestStatus = RequestStatus.QUEUED

    def __post_init__(self):
        """Reject malformed native values without I/O or identity generation.

        Raises:
            ValueError: Identity, reference or status has the wrong meaning/type.
        """
        if (not isinstance(self.uid, UUID) or not isinstance(self.reference, str)
                or not self.reference.strip() or not isinstance(self.status, RequestStatus)):
            raise ValueError("invalid request")

    def cancel(self) -> "Request":
        """Cancel eligible work while preserving identity; repetition is unchanged.

        Returns:
            An immutable cancelled request, or self for an already cancelled request.

        Raises:
            RequestAlreadyCollected: A collected request cannot be cancelled.
        """
        if self.status is RequestStatus.COLLECTED:
            raise RequestAlreadyCollected("collected request cannot be cancelled")
        return self if self.status is RequestStatus.CANCELLED else replace(self, status=RequestStatus.CANCELLED)


@dataclass(frozen=True)
class RequestNote:
    """An independently identified one-to-one record, not its parent's identity.

    Attributes:
        uid: Permanent independent note UUID, retained on metadata replacement.
        request_uid: UUID reference to the request; uniqueness is separate from uid.
        text: Current note metadata, with no historical replay promise.
    """

    uid: UUID
    request_uid: UUID
    text: str

    def __post_init__(self):
        """Validate native field types without inventing record identities.

        Raises:
            ValueError: UUID references or text are malformed.
        """
        if not isinstance(self.uid, UUID) or not isinstance(self.request_uid, UUID) or not isinstance(self.text, str):
            raise ValueError("invalid request note")
