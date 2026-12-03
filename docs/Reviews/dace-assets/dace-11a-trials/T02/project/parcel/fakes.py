"""Provide a deterministic, network-free substitute for local composition/tests."""

from collections.abc import Iterable

from parcel.domain.errors import AvailabilityUnavailable


class FakeAvailability:
    """Implement the availability contract using an exact set and outage switch.

    This is a test fixture, not an actual provider adapter. It performs no I/O.

    Attributes:
        calls: Destination identifiers observed in invocation order, including
            calls that raise the simulated outage.
    """

    def __init__(self, served_destinations: Iterable[str] = (), *, unavailable: bool = False):
        """Copy fixture configuration and initialize an empty invocation record.

        Args:
            served_destinations: Exact identifiers to consider served.
            unavailable: Whether every query should report a simulated outage.
        """
        self._served_destinations = frozenset(served_destinations)
        self._unavailable = unavailable
        self.calls: list[str] = []

    def is_served(self, destination: str) -> bool:
        """Record a query and return the configured membership observation.

        Args:
            destination: Exact identifier checked without normalization.

        Returns:
            True if configured served, otherwise False.

        Raises:
            AvailabilityUnavailable: The fixture simulates a provider outage.
        """
        self.calls.append(destination)
        if self._unavailable:
            raise AvailabilityUnavailable("simulated availability provider outage")
        return destination in self._served_destinations
