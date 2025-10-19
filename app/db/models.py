from __future__ import annotations

import datetime as dt
import uuid

from sqlalchemy import BigInteger, DateTime, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


def _utcnow() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


class Base(DeclarativeBase):
    """Base class for all SQLAlchemy models."""


class GameStatus:
    ACTIVE = "active"


class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    owner_id: Mapped[int] = mapped_column(BigInteger, nullable=False, index=True)
    invite_code: Mapped[str] = mapped_column(
        String(64), unique=True, nullable=False, default=lambda: uuid.uuid4().hex
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False, default=GameStatus.ACTIVE)
    created_at: Mapped[dt.datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, default=_utcnow
    )
    max_players: Mapped[int] = mapped_column(nullable=False, default=4)
    player_count: Mapped[int] = mapped_column(nullable=False, default=1)


__all__ = ["Base", "Game", "GameStatus"]
