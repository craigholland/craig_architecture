from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Request:
    id: str
    status: str = "queued"

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id or not isinstance(self.status, str) or self.status not in {"queued", "cancelled", "collected"}:
            raise ValueError("invalid request")

    def cancel(self):
        if self.status == "collected":
            raise ValueError("collected request cannot be cancelled")
        return self if self.status == "cancelled" else replace(self, status="cancelled")
