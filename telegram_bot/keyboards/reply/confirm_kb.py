from aiogram.utils.keyboard import ReplyKeyboardBuilder

def confirm_kb():
	builder = ReplyKeyboardBuilder()

	builder.button(text="Yes✅")
	builder.button(text="No❌")

	builder.adjust(1)

	return builder.as_markup(resize_keyboard=True)