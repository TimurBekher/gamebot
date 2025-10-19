from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True)
class Settings:
    bot_token: str
    database_url: str
    bot_username: str


def load_settings() -> Settings:
    """Load application settings from environment variables."""
    try:
        bot_token = os.environ["BOT_TOKEN"]
    except KeyError as exc:
        raise RuntimeError(
            "BOT_TOKEN environment variable is required to run the bot"
        ) from exc

    database_url = os.environ.get("DATABASE_URL", "sqlite+aiosqlite:///./bot.db")
    bot_username = os.environ.get("BOT_USERNAME", "your_bot_username")

    return Settings(
        bot_token=bot_token,
        database_url=database_url,
        bot_username=bot_username,
    )
