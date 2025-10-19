from __future__ import annotations

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.services.game_service import GameInvitation, GameService


def create_router(game_service: GameService) -> Router:
    router = Router()

    @router.message(Command("create_game"))
    async def handle_create_game(message: Message) -> None:
        if message.from_user is None:
            return

        invitation: GameInvitation = await game_service.create_game(message.from_user.id)
        await message.answer(
            "\n".join(
                [
                    "Игра создана!",
                    "Пригласи друзей по ссылке:",
                    invitation.invite_link,
                    "Игроков (кроме тебя): 3",
                    f"Идентификатор игры: {invitation.game_id}",
                ]
            )
        )

    return router


__all__ = ["create_router"]
