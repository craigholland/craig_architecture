"""Coordinate confirmation using an explicitly supplied storage capability.

Lifecycle rules remain in the domain; concrete adapters are chosen by callers.
"""

from appointment_trial.contracts.appointments import AppointmentRepository
from appointment_trial.domain.appointments import Appointment
from appointment_trial.domain.appointments import normalize_reference


class ConfirmAppointment:
    """Load, confirm and save an appointment through an injected repository."""

    def __init__(self, repository: AppointmentRepository) -> None:
        """Retain the consuming capability without loading or modifying data.

        Args:
            repository: Storage implementation chosen by outer composition.
        """
        self._repository = repository

    def execute(self, reference: str) -> Appointment:
        """Confirm a stored requested appointment and persist its replacement.

        Args:
            reference: Appointment lookup reference; outer whitespace is trimmed.

        Returns:
            The confirmed immutable snapshot after save returns successfully.

        Raises:
            InvalidAppointmentReference: The input is not a nonblank string.
            AppointmentNotFound: Load or replacement finds no appointment.
            InvalidAppointmentTransition: The loaded appointment is not requested.

        No save occurs after invalid input, missing data or a rejected transition.
        No notifications, retry or transaction mechanism is implied.
        """
        canonical = normalize_reference(reference)
        appointment = self._repository.load(canonical)
        confirmed = appointment.confirm()
        self._repository.save(confirmed)
        return confirmed
