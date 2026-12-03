"""Own application failures without provider or transport dependencies."""


class InvalidWeight(ValueError):
    """Raised when a weight is not positive integer grams, including booleans."""


class UnsupportedDestination(Exception):
    """Raised when a completed availability query says a destination is unserved."""


class AvailabilityUnavailable(Exception):
    """Raised when availability cannot be determined because its provider is down.

    A future provider adapter must translate its outage errors into this failure;
    it must not report an outage as an unsupported destination.
    """
