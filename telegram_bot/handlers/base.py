from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()

@router.message(CommandStart)
async def test_message(message: Message):
	await message.answer("Hi")