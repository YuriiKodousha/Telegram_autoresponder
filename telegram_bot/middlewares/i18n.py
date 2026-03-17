from aiogram.utils.i18n import I18n
from aiogram.utils.i18n.middleware import I18nMiddleware

i18n = I18n(
	path="locales",
	default_locale="en",
	domain="messages"
)


class DatabaseI18nMiddleware(I18nMiddleware):
	async def  get_locale(self, event, data):
		session =  data.get("session")
		user = data.get("db_user")

		if user and user is not None:
			return user.language
		
		return self.i18n.default_locale
	