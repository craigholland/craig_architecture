"""Coordinate native pricing with an explicitly supplied availability capability."""

from parcel.contracts import Availability
from parcel.domain import price_cents
from parcel.domain.errors import UnsupportedDestination


def quote(weight_grams: int, destination: str, availability: Availability) -> int:
    """Request a current availability observation and return a valid quote.

    Validate weight before invoking availability. For each valid request, query
    exactly once; do not cache or retry. The result is an observation, not a
    reservation or a guarantee of future service.

    Args:
        weight_grams: Positive integer grams; booleans are invalid.
        destination: Opaque destination identifier passed unchanged to the port.
        availability: Caller-selected implementation of the owned capability.

    Returns:
        The native price in integer cents when the destination is served.

    Raises:
        InvalidWeight: Weight validation failed, before any capability call.
        UnsupportedDestination: The completed query reports no service.
        AvailabilityUnavailable: The supplied capability reports an outage.
    """
    amount = price_cents(weight_grams)
    if not availability.is_served(destination):
        raise UnsupportedDestination(f"destination is not served: {destination}")
    return amount
