from datetime import UTC, datetime

from sqlalchemy import JSON, Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Report(Base):
    __tablename__ = "reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    council_slug: Mapped[str] = mapped_column(String(64), index=True)
    category: Mapped[str] = mapped_column(String(64), index=True)
    resident_name: Mapped[str] = mapped_column(String(255))
    resident_email: Mapped[str] = mapped_column(String(255))
    resident_address: Mapped[str] = mapped_column(Text)
    incident_address: Mapped[str] = mapped_column(Text)
    incident_latitude: Mapped[float] = mapped_column()
    incident_longitude: Mapped[float] = mapped_column()
    description: Mapped[str] = mapped_column(Text)
    camera_source: Mapped[str] = mapped_column(String(64))
    photo_captured_at: Mapped[str] = mapped_column(String(64))
    photo_sha256: Mapped[str] = mapped_column(String(64), index=True)
    photo_path: Mapped[str] = mapped_column(Text)
    location_match_meters: Mapped[int] = mapped_column(Integer)
    is_blocked: Mapped[bool] = mapped_column(Boolean, default=False)
    spam_score: Mapped[int] = mapped_column(Integer, default=0)
    spam_reasons: Mapped[list[str]] = mapped_column(JSON, default=list)
    route_summary: Mapped[dict] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
