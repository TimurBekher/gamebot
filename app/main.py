from __future__ import annotations

import asyncio

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode

from app.bot.handlers.game import create_router
from app.config import load_settings
from app.db.session import Database
from app.services.game_service import GameService


async def main() -> None:
    settings = load_settings()
    database = Database(settings)
    await database.init_models()

    bot = Bot(token=settings.bot_token, parse_mode=ParseMode.HTML)
    dispatcher = Dispatcher()

    game_service = GameService(database.session_factory, settings)
    dispatcher.include_router(create_router(game_service))

    await bot.delete_webhook(drop_pending_updates=True)
    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
