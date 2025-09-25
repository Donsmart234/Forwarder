from telethon import TelegramClient, events

api_id = 24896249          # replace with your api_id
api_hash = "b4190fb7f3fb5fd1df3f323930837755"  # replace with your api_hash
source_chat = --1002376087983  # replace with your source group ID
target_chat = --1003175477698  # replace with your private group/channel ID

client = TelegramClient("forwarder", api_id, api_hash)

@client.on(events.NewMessage(chats=source_chat))
async def forward(event):
    await client.send_message(target_chat, event.message)

client.start()
client.run_until_disconnected()
