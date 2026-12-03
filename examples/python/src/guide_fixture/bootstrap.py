"""Select a tiny memory composition without creating resources during import."""

from guide_fixture.adapters import MemoryStore
from guide_fixture.application import cancel, create_request


def demo():
    """Create and cancel through the same real port path used by tests.

    Returns:
        A cancelled native request whose application-generated uid is preserved.
    """
    store = MemoryStore()
    request = create_request(store, "example")
    return cancel(store, request.uid)
