from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.config import Settings
from app.db.models import Game, GameStatus


@dataclass(slots=True)
class GameInvitation:
    game_id: int
    invite_code: str
    invite_link: str
    max_players: int


class GameService:
    """Business logic related to game rooms."""

    def __init__(self, session_factory: async_sessionmaker[AsyncSession], settings: Settings) -> None:
        self._session_factory = session_factory
        self._settings = settings

    async def create_game(self, owner_id: int, max_players: int = 4) -> GameInvitation:
        async with self._session_factory() as session:  # type: ignore[call-arg]
            game = Game(
                owner_id=owner_id,
                status=GameStatus.ACTIVE,
                max_players=max_players,
                player_count=1,
            )
            session.add(game)
            await session.flush()
            await session.commit()

            invite_link = (
                f"https://t.me/{self._settings.bot_username}?start={game.invite_code}"
            )
            return GameInvitation(
                game_id=game.id,
                invite_code=game.invite_code,
                invite_link=invite_link,
                max_players=game.max_players,
            )


__all__ = ["GameInvitation", "GameService"]
