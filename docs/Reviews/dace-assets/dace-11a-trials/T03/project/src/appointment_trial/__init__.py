"""Expose the bounded appointment API without constructing runtime state.

Callers create a repository and inject it into ConfirmAppointment explicitly.
"""

from appointment_trial.application import ConfirmAppointment
from appointment_trial.contracts.appointments import AppointmentRepository
from appointment_trial.domain.appointments import Appointment
from appointment_trial.domain.appointments import AppointmentStatus
from appointment_trial.domain.errors import AppointmentNotFound
from appointment_trial.domain.errors import InvalidAppointmentReference
from appointment_trial.domain.errors import InvalidAppointmentTransition
from appointment_trial.in_memory import InMemoryAppointmentRepository

__all__ = [
    "Appointment", "AppointmentStatus", "AppointmentRepository",
    "AppointmentNotFound", "ConfirmAppointment", "InMemoryAppointmentRepository",
    "InvalidAppointmentReference", "InvalidAppointmentTransition",
]
