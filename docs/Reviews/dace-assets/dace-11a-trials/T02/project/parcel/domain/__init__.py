"""Own parcel weight validation and pricing, independent of external services."""

from parcel.domain.errors import InvalidWeight


def price_cents(weight_grams: int) -> int:
    """Calculate 500 cents plus 100 per started 1000 grams.

    Args:
        weight_grams: Positive integer grams; booleans are invalid.

    Returns:
        An exact integer amount in cents, with no availability claim.

    Raises:
        InvalidWeight: The weight is not a positive integer or is a boolean.
    """
    if isinstance(weight_grams, bool) or not isinstance(weight_grams, int):
        raise InvalidWeight("weight must be a positive integer number of grams")
    if weight_grams <= 0:
        raise InvalidWeight("weight must be a positive integer number of grams")
    return 500 + 100 * ((weight_grams + 999) // 1000)
