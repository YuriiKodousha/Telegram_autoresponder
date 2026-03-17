import asyncio

from aiogram import Router, F
from aiogram.filters import CommandStart, StateFilter
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext

from states.confirm_state import ConfirmationState
from keyboards.reply.confirm_kb import confirm_kb 
router = Router()


@router.message(ConfirmationState.waiting_for_confirmation, F.text == "Yes✅")
async def confirm_yes_handler(message: Message, state: FSMContext):
	data = await state.get_data()
	next_state = data.get("next_state")
	function_dict = data.get("fun_dict", {})
	run_fun = function_dict.get("run_fun")
	args = function_dict.get("run_fun_args", {})
	kwargs = function_dict.get("run_fun_kwargs", {})

	if run_fun is not None:
		await run_fun(*args, **kwargs)

	if next_state is not None:
		await state.set_state(next_state)


@router.message(ConfirmationState.waiting_for_confirmation, F.text == "No❌")
async def confirm_no_handler(message: Message, state: FSMContext):
	data = await state.get_data()
	next_state = data.get("next_state")
	prev_state = data.get("prev_state")

	function_dict = data.get("no_fun_dict", {})
	run_fun = function_dict.get("run_fun")
	args = function_dict.get("run_fun_args", {})
	kwargs = function_dict.get("run_fun_kwargs", {})

	if run_fun is not None:
		await run_fun(*args, **kwargs)

	if next_state is not None:
		await state.set_state(next_state)

	elif prev_state is not None:
		await state.set_state(prev_state)