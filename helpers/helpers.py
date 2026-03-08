import asyncio


async def delete_later(client, chat_id, msg_id, seconds):
	await asyncio.sleep(seconds)
	await client.delete_messages(chat_id, msg_id)
