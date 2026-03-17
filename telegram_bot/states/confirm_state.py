from aiogram.fsm.state import StatesGroup, State

class ConfirmationState(StatesGroup):
	waiting_for_confirmation = State()