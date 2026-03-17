from aiogram import Dispatcher
from middlewares.db import DBMiddleware
from middlewares.i18n import i18n, DatabaseI18nMiddleware

from db.session import async_session
from handlers import base, confirm_handler

def setup(dp: Dispatcher):

	dp.message.middleware(DBMiddleware(async_session))
	dp.message.middleware(DatabaseI18nMiddleware(i18n)) 

	dp.include_routers(base.router, confirm_handler.router)

