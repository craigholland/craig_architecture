from .domain import Request


class MemoryStore:
    def __init__(self, initial: Request):
        self.rows = {initial.id: initial}
        self.writes = 0

    def load(self, identity: str) -> Request:
        return self.rows[identity]

    def save(self, request: Request) -> None:
        self.rows[request.id] = request
        self.writes += 1
