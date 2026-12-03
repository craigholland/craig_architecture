from typing import Protocol
from .domain import Request


class RequestStore(Protocol):
    def load(self, identity: str) -> Request: ...
    def save(self, request: Request) -> None: ...
