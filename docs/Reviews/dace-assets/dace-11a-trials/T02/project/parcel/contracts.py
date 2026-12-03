"""Define the quotation application's inward-owned availability capability."""

from typing import Protocol


class Availability(Protocol):
    """Observe destination service availability for the consuming quote operation.

    Implementations own external representation and error translation. They must
    return a boolean or raise AvailabilityUnavailable for a provider outage.
    No booking, network implementation, caching, or freshness duration is promised.
    """

    def is_served(self, destination: str) -> bool:
        """Check whether the exact supplied destination is currently served.

        Args:
            destination: Opaque destination identifier, without normalization.

        Returns:
            True for served; False for known unsupported destinations.

        Raises:
            AvailabilityUnavailable: The provider cannot determine availability.
        """
        ...
