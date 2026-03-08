from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from contextlib import asynccontextmanager
from typing import AsyncGenerator
from sqlalchemy import select, text

from core.config import settings
from db.models.Base import Base

from db.models.User import User
from db.models.Message import Message
from db.models.Chat import Chat

engine = create_async_engine(
	url=settings.DATABASE_URL,
	echo=True
)

async_session = async_sessionmaker(
	engine,
	expire_on_commit=False,
	class_=AsyncSession
)



@asynccontextmanager
async def get_session() -> AsyncGenerator[AsyncSession, None]:
	async with async_session() as session:
		yield session


async def check_connection():
	try:
		async with get_session() as session:
			session.execute(text("SELECT 1;"))
		print('\n\n----------- Connection successful !')
	except Exception as e:
		print('\n\n----------- Connection failed ! ERROR : ', e)

# async def init_db() -> None:
# 	async with engine.begin() as conn:
# 		await conn.run_sync(Base.metadata.create_all)