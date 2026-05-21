from typing import Never

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from .router import main_router


_bot = None
_dp = None


def create_bot(token: str) -> Bot:
    global _bot
    if _bot:
        return _bot

    _bot = Bot(token=token)
    return _bot


def get_bot() -> Bot | Never:
    if _bot is None:
        raise RuntimeError("Bot is not created!")
    return _bot


def create_dp() -> Dispatcher:
    global _dp
    if _dp:
        return _dp

    _dp = Dispatcher(storage=MemoryStorage())
    _dp.include_router(main_router)
    return _dp


def get_dp() -> Dispatcher:
    if _dp is None:
        raise RuntimeError("Dispatcher is not created!")
    return _dp
