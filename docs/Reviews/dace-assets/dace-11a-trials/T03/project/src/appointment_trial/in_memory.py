"""Implement the consuming storage contract with instance-local memory.

Only immutable native appointment snapshots are stored. This adapter performs
no disk, database, network or publication operations.
"""

from collections.abc import Iterable

from appointment_trial.domain.appointments import Appointment
from appointment_trial.domain.appointments import normalize_reference
from appointment_trial.domain.errors import AppointmentNotFound


class InMemoryAppointmentRepository:
    """Store snapshots by canonical reference for a single process instance.

    This is a synchronous demonstration adapter without locks or durability.
    Different repository instances do not share state.
    """

    def __init__(self, appointments: Iterable[Appointment] = ()) -> None:
        """Seed instance-local storage without creating external resources.

        Args:
            appointments: Initial snapshots; the last duplicate reference wins.
        """
        self._appointments = {item.reference: item for item in appointments}

    def load(self, reference: str) -> Appointment:
        """Look up the stored immutable snapshot using a trimmed reference.

        Args:
            reference: Case-sensitive appointment reference.

        Returns:
            The stored native snapshot, safe to share through its public API.

        Raises:
            InvalidAppointmentReference: Input is not a nonblank string.
            AppointmentNotFound: No snapshot has the canonical reference.
        """
        canonical = normalize_reference(reference)
        try:
            return self._appointments[canonical]
        except KeyError:
            raise AppointmentNotFound(f"No appointment {canonical!r}.") from None

    def save(self, appointment: Appointment) -> None:
        """Replace an existing snapshot without checking lifecycle policy again.

        Args:
            appointment: Valid native snapshot whose reference already exists.

        Raises:
            AppointmentNotFound: The reference is absent; this method never inserts.
        """
        if appointment.reference not in self._appointments:
            raise AppointmentNotFound(f"No appointment {appointment.reference!r}.")
        self._appointments[appointment.reference] = appointment
