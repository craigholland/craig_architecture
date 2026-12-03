"""Define storage behavior consumed by appointment confirmation.

Infrastructure implements this application-owned contract through structural
substitution; no runtime Protocol inspection or database is required.
"""

from typing import Protocol

from appointment_trial.domain.appointments import Appointment


class AppointmentRepository(Protocol):
    """Load and replace native snapshots for the confirmation application.

    Implementations use canonical case-sensitive references and expose absence
    with AppointmentNotFound. A save makes its value visible to subsequent loads.
    This exercise promises no concurrency, transaction or durability guarantee.
    """

    def load(self, reference: str) -> Appointment:
        """Return the stored native snapshot without altering it.

        Args:
            reference: Valid canonical appointment reference.

        Returns:
            The currently stored immutable appointment snapshot.

        Raises:
            AppointmentNotFound: No appointment has this reference.
        """
        ...

    def save(self, appointment: Appointment) -> None:
        """Replace an existing appointment with a new native snapshot.

        Args:
            appointment: Valid replacement with the existing stable reference.

        Raises:
            AppointmentNotFound: No existing appointment has this reference.
        """
        ...
