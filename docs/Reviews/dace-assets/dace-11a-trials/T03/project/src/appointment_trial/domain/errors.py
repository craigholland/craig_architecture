"""Centralize application-defined failures for the appointment concept.

These errors depend only on Python and carry no storage or framework objects.
"""


class InvalidAppointmentReference(ValueError):
    """Raised when an input reference is not a nonblank string."""


class InvalidAppointmentTransition(ValueError):
    """Raised when confirm or cancel is forbidden from the current status."""


class AppointmentNotFound(LookupError):
    """Raised when the repository has no appointment for a valid reference."""
