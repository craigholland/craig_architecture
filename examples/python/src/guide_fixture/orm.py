"""Own selected ORM representations; import declares mappings, never a database.

Uuid preserves Python UUID values and uses native SQL UUID on supporting engines;
the tested SQLite dialect represents them as CHAR(32), not a native SQL UUID type.
Application behavior supplies identities; no Python/server UUID default is defined.
"""

from uuid import UUID

from sqlalchemy import ForeignKey, MetaData, String, UniqueConstraint, Uuid
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Own only this fixture's metadata; no common domain ancestry is required."""

    metadata = MetaData(naming_convention={"pk": "pk_%(table_name)s"})


class RequestRow(Base):
    """Store request state with independent uid and separate reference uniqueness."""

    __tablename__ = "request"
    __table_args__ = (UniqueConstraint("reference", name="uq_request_reference"),)
    uid: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    reference: Mapped[str] = mapped_column(String(80), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False)


class RequestNoteRow(Base):
    """Store one note per request without using its foreign key as primary identity."""

    __tablename__ = "request_note"
    __table_args__ = (UniqueConstraint("request_uid", name="uq_note_request_uid"),)
    uid: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    request_uid: Mapped[UUID] = mapped_column(ForeignKey("request.uid"), nullable=False)
    text: Mapped[str] = mapped_column(String(200), nullable=False)
