from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from core.config import settings
from bot.setup import setup

bot = Bot(settings.TG_BOT_TOKEN)

storage = MemoryStorage()
dp = Dispatcher(storage=storage)

setup(dp)