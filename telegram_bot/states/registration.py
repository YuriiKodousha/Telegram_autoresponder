from aiogram.fsm.state import StatesGroup, State

class RegistrationForm(StatesGroup):
	registration_accept = State()
	rules_form = State()
	waiting_for_phone_number = State()
	waiting_for_telegram_code = State()