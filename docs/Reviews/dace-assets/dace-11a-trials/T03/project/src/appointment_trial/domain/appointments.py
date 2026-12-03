"""Own canonical references and immutable appointment lifecycle snapshots.

There are no repositories, external effects or generated identities here.
"""

from dataclasses import dataclass, field
from enum import Enum

from appointment_trial.domain.errors import InvalidAppointmentReference
from appointment_trial.domain.errors import InvalidAppointmentTransition


class AppointmentStatus(str, Enum):
    """Identify the appointment's requested, confirmed or cancelled state."""

    REQUESTED = "requested"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


def normalize_reference(reference: str) -> str:
    """Validate and trim an appointment reference without changing its case.

    Args:
        reference: Input business reference; internal whitespace is significant.

    Returns:
        The reference with leading and trailing whitespace removed.

    Raises:
        InvalidAppointmentReference: Input is not a string or trims to empty.
    """
    if not isinstance(reference, str) or not reference.strip():
        raise InvalidAppointmentReference("Reference must be a nonblank string.")
    return reference.strip()


@dataclass(frozen=True)
class Appointment:
    """Represent one appointment as a valid, immutable lifecycle snapshot.

    New construction always requests the appointment. Transitions return a new
    snapshot with the same reference; they do not mutate the previous snapshot.
    The reference is the case-sensitive lookup identity within this exercise.

    Attributes:
        reference: Nonblank trimmed business reference, stable through transitions.
        status: Requested at creation; changed only by confirm or cancel.
    """

    reference: str
    status: AppointmentStatus = field(default=AppointmentStatus.REQUESTED, init=False)

    def __post_init__(self) -> None:
        """Canonicalize the reference before exposing a new valid snapshot.

        Raises:
            InvalidAppointmentReference: The supplied reference is invalid.
        """
        object.__setattr__(self, "reference", normalize_reference(self.reference))

    def confirm(self) -> "Appointment":
        """Confirm this requested appointment without external effects.

        Returns:
            A confirmed snapshot with this appointment's reference.

        Raises:
            InvalidAppointmentTransition: This appointment is not requested.
        """
        return self._transition(AppointmentStatus.CONFIRMED)

    def cancel(self) -> "Appointment":
        """Cancel this requested or confirmed appointment.

        Returns:
            A cancelled snapshot with this appointment's reference.

        Raises:
            InvalidAppointmentTransition: This appointment is already cancelled.
        """
        return self._transition(AppointmentStatus.CANCELLED)

    def _transition(self, target: AppointmentStatus) -> "Appointment":
        """Check the complete transition rule and construct a replacement value.

        Args:
            target: Requested destination from an owned lifecycle operation.

        Returns:
            A new snapshot after an allowed transition.

        Raises:
            InvalidAppointmentTransition: The current/target pair is not allowed.
        """
        allowed = {
            (AppointmentStatus.REQUESTED, AppointmentStatus.CONFIRMED),
            (AppointmentStatus.REQUESTED, AppointmentStatus.CANCELLED),
            (AppointmentStatus.CONFIRMED, AppointmentStatus.CANCELLED),
        }
        if (self.status, target) not in allowed:
            raise InvalidAppointmentTransition(
                f"Cannot transition appointment {self.reference!r} "
                f"from {self.status.value} to {target.value}."
            )
        replacement = Appointment(self.reference)
        object.__setattr__(replacement, "status", target)
        return replacement
