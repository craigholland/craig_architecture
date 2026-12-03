"""Expose the confirmation application's storage capability contract.

Contracts define consuming needs; importing them creates no adapters or state.
"""

from appointment_trial.contracts.appointments import AppointmentRepository

__all__ = ["AppointmentRepository"]
