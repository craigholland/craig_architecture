"""Expose framework-independent request concepts; import opens no resources."""

from guide_fixture.domain.requests import Request, RequestNote, RequestStatus

__all__ = ["Request", "RequestNote", "RequestStatus"]
