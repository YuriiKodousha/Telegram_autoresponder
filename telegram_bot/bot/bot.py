from aiogram import Bot, Dispatcher


from core.config import settings
from bot.setup import setup

dp = Dispatcher()
bot = Bot(settings.TG_BOT_TOKEN)

setup(dp)