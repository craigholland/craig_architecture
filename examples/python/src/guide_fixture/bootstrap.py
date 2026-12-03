from .adapters import MemoryStore
from .application import cancel
from .domain import Request


def demo():
    store = MemoryStore(Request("example"))
    return cancel(store, "example")
