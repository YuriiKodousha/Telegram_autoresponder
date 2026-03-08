from aiogram import BaseMiddleware
from db.session import async_session, get_session
from db.models.User import User
from sqlalchemy import select

class DBMiddleware(BaseMiddleware):
	def __init__(self, sessionmaker):
		self.sessionmaker = sessionmaker

	async def __call__(self, handler, event, data):
		async with get_session() as session:
			telegram_user = data.get("event_from_user")

			if telegram_user:
				stmt = select(User).where(User.telegram_id == telegram_user.id)
				result = await session.execute(stmt)
				user = result.scalar_one_or_none()

				if not user:
					data["message_to_user"] = "You are not authorized"

				data["db_user"] = user

				return await handler(event, data)