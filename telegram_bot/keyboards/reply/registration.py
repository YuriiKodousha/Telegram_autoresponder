from aiogram.utils.keyboard import ReplyKeyboardBuilder


def share_phone_kb():
	builder = ReplyKeyboardBuilder()

	builder.button(text="Share phone", request_contact=True)
	
	builder.adjust(1)
	return builder.as_markup(resize_keyboard=True)