from .domain import Request
from .ports import RequestStore


def cancel(store: RequestStore, identity: str) -> Request:
    current = store.load(identity)
    result = current.cancel()
    if result != current:
        store.save(result)
    return result
