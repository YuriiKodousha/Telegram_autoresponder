from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, Request
from aiogram.types import Update

from core.config import settings
from bot.bot import dp, bot
from db.session import check_connection
from scrapper.manager_instance import playwright_manager

WEBHOOK_PATH = f"/bot/{settings.TG_BOT_TOKEN}"
WEBHOOK_URL = f"{settings.TG_BOT_SERVER}{WEBHOOK_PATH}"


@asynccontextmanager
async def lifespan(app: FastAPI):
	await bot.set_webhook(WEBHOOK_URL)
	await playwright_manager.start()
	print("Bot started")

	# await init_db()
	await check_connection()
	print("DataBase ready!")
	yield
	await playwright_manager.stop()
	print("Bot stopped")


app = FastAPI(lifespan=lifespan)

@app.post(WEBHOOK_PATH)
async def webhook_handler(request: Request):
	print(request)

	update = Update.model_validate(await request.json())
	await dp.feed_update(bot, update)
	return {"ok": True}

	

if __name__ == "__main__":

	uvicorn.run(app="main:app", host=settings.HOST_URL, port=settings.HOST_PORT, reload=True)