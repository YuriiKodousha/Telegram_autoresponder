import asyncio

from aiogram import Router, F
from aiogram.filters import CommandStart, StateFilter
from aiogram.types import Message, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext

from states.registration import RegistrationForm
from states.confirm_state import ConfirmationState

from keyboards.reply.confirm_kb import confirm_kb
from keyboards.reply.registration import share_phone_kb 

from scrapper.mark1 import get_user_api_data
from scrapper.manager_instance import playwright_manager
router = Router()

@router.message(CommandStart, StateFilter(None))
async def test_message(message: Message, state: FSMContext, db_user):
	current_state = await state.get_state()
	print(current_state)
	if current_state is not None:
			return
	
	if db_user is None:
		await message.answer("He i dont saw you before you need to register to use autoresponder!")

		await message.answer(
			"Do you want to register", 
			reply_markup=confirm_kb()
		)

		await state.set_state(RegistrationForm.registration_accept)



@router.message(RegistrationForm.registration_accept)
async def accept_rules(message: Message, state: FSMContext):
	if message.text == "Yes✅":
# 		message_to_reply = await message.reply("So then you need to read this rules and accept or cancel it.", reply_markup=ReplyKeyboardRemove()
# )
# 		await asyncio.sleep(2)

		await message.answer("But first you need to share your phone number", reply_markup=share_phone_kb())
		await state.set_state(RegistrationForm.waiting_for_phone_number)

@router.message(RegistrationForm.waiting_for_phone_number, F.contact)
async def get_phone_number(message: Message, state: FSMContext):
	phone = message.contact.phone_number
	phone = phone if not phone.startswith("+") else "+"+phone 
	
	await playwright_manager.create_session(
		message.from_user.id, phone)

	await message.answer(
        "Telegram sent you a login code. Send it here."
    )
	await state.set_state(RegistrationForm.waiting_for_telegram_code)


@router.message(RegistrationForm.waiting_for_telegram_code)
async def get_telegram_confirm_code(message: Message, state: FSMContext):
	verify_code = message.text
	print(f"{message.from_user.first_name}: code: {verify_code}")
	user_api_data = await playwright_manager.submit_code(
		message.from_user.id, verify_code)

	await message.answer("Thank you, now you will added to the database (after @YuriiTkachenko will set this up)", reply_markup=ReplyKeyboardRemove())
	await message.answer(f"Your data: {user_api_data}")
