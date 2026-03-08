from telethon import TelegramClient, events
from datetime import datetime, timedelta
from typing import Optional
import asyncio

from helpers.helpers import delete_later

API_ID = '36369071'
API_HASH = 'ae34760620cdcadd4506910366913e8d'
phone = '+380974236729'

save_message_chat_id = 696205116

absent_until: Optional[datetime] = datetime.now() + timedelta(minutes=5)

last_response = {}

client = TelegramClient('session', api_id=API_ID, api_hash=API_HASH)

message_count = 0

@client.on(events.NewMessage(incoming=True))
async def auto_respond(event: events.NewMessage.Event):
	global message_count
	try:
		if event.is_private and not event.message.out:
			sender = await event.get_sender()
			user_id = sender.id

			print(f"{message_count}: Message id: {event.message.id}")
			print(f"HERE EVENT -> {vars(event)} \n_________\n {event}")

			message_count += 1

			last_time = last_response.get(user_id)

			# if last_time and datetime.now() - last_time < timedelta(minutes=5):
			# 	return
			
			if absent_until >= datetime.now():
				await event.respond(f"Hmmm hi, he's busy trying to set me up right now. And if you want to help, you can try writing this message below and you'll get a time when he gets back :) @wa1nuTTy_bot")

				await event.respond("!important")
		
			last_response[user_id] = datetime.now()

			print(event)

			print(last_response)


	except Exception as e:
		print(str(e))


@client.on(events.NewMessage(outgoing=True, pattern='!important'))
async def send_time(event: events.NewMessage.Event):
	try:
		if event.is_private:
			message_to_delete = await event.respond(f'He`ll return at: {absent_until.strftime("H%:%M")}')
			await asyncio.sleep(5)
			await client.delete_messages(event.chat_id, message_to_delete.id)
	except Exception as e:
		print(str(e))


@client.on(events.NewMessage(pattern="!message"))
async def handle_message(event: events.NewMessage.Event):
    try:
        if event.is_private:
            message = await client.get_messages(event.chat_id, ids=371751)

            if message:
                await event.respond(message.text)
            else:
                await event.respond("Message not found")

    except Exception as e:
        print(str(e))


photo_obj = None  # глобальна змінна для останнього фото

# Хендлер для будь-якого повідомлення (вхідного або вихідного)
@client.on(events.NewMessage)
async def track_photos(event: events.NewMessage.Event):
	global photo_obj
	try:
		if event.message.media:
			photo_obj = event.message.media
			print(photo_obj)
			print(f"Фото збережено! Message id: {event.message.id}")
	except Exception as e:
			print("Помилка при збереженні фото:", str(e))


# Хендлер для команди !photo
@client.on(events.NewMessage(pattern="!photo"))
async def handle_photo_message(event: events.NewMessage.Event):
    global photo_obj
    try:
        if photo_obj:
            await client.download_media(photo_obj, file="photo.png")
            await event.reply("Фото завантажено ✅")
        else:
            await event.reply("Фото ще не збережено ❌")
    except Exception as e:
        print("Помилка при відправці фото:", str(e))



@client.on(events.NewMessage(outgoing=True))
async def track(event: events.NewMessage.Event):
	global absent_until
	global message_count
	try:
		if event.is_private:
			chat = await event.get_chat()

			print(f"{message_count}: Message id: {event.message.id}")

			message_count += 1

			print("HERE EVENT ->", event)

			print("Event message:", event.message)
			print("Event media:", event.message.media)
			print("Sender:", await event.get_sender())

			if hasattr(chat, 'id'):

				if chat.id == save_message_chat_id:
					if my_message := event.message.message:
						if ':' in my_message:
							time = datetime.strptime(event.message.message, "%H:%M").time()
							absent_until = datetime.combine(datetime.now().date(), time)
						elif my_message.isdigit():
							absent_until = datetime.now() + timedelta(minutes=int(my_message))
						
						await client.delete_messages(event.chat_id, event.message.id)
						remaining = absent_until - datetime.now()

						message_to_delete = await event.respond(f"Time recorded to: {datetime.strftime(absent_until, "%H:%M")}")
						
						asyncio.create_task(
							delete_later(client, event.chat, message_to_delete.id, remaining.total_seconds())
						)

				print(f"Absent time updated successfully: {absent_until}")



				last_response[chat.id] = datetime.now()

	except Exception as e:
		print(str(e))


async def main():
    print("Starting Telegram client...")
    await client.start(phone)
    print("Client started. Waiting for messages...")
    await client.run_until_disconnected()


if __name__ == "__main__":
    asyncio.run(main())