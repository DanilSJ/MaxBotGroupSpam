import asyncio
import random
from pathlib import Path
from pymax import MaxClient
from core.config import settings

client = MaxClient(phone=settings.PHONE, session_name="session/session")

AVATAR_FOLDER = Path("./avatars")
AVATARS = list(AVATAR_FOLDER.glob("*.jpg")) + list(AVATAR_FOLDER.glob("*.png"))

GROUP_LINKS = settings.GROUP_LINKS

CHANNEL_LINKS = settings.CHANNEL_LINKS

background_tasks = set()


@client.on_start
async def on_start():
    print(f"Userbot запущен. ID: {client.me.id}")
    task1 = asyncio.create_task(auto_change_profile())
    task2 = asyncio.create_task(auto_rejoin_groups())
    task3 = asyncio.create_task(auto_join_channels())

    background_tasks.add(task1)
    background_tasks.add(task2)
    background_tasks.add(task3)

    task1.add_done_callback(background_tasks.discard)
    task2.add_done_callback(background_tasks.discard)
    task3.add_done_callback(background_tasks.discard)


@client.on_message()
async def auto_reply(message):
    text = message.text.strip()

    if text.startswith("/setreply"):
        arg = text[len("/setreply") :].strip()
        if arg == "0":
            await client.send_message(
                chat_id=message.chat_id,
                text="Возврат к рандомным стихам PUSHKINA ✅",
                reply_to=message.id,
            )
        elif arg:
            REPLY_TEXT = arg
            await client.send_message(
                chat_id=message.chat_id,
                text=f"Текст автоответа изменён на:\n{REPLY_TEXT}",
                reply_to=message.id,
            )
        else:
            await client.send_message(
                chat_id=message.chat_id,
                text="Ошибка: укажите текст или 0 для возврата к стихам.",
                reply_to=message.id,
            )
        return

    reply_text = settings.REPLY_TEXT or random.choice(settings.PUSHKIN_QUATRAINS)
    print(f"[{message.chat_id}] {message.sender}: {message.text}")
    for _ in range(settings.REPLY_COUNT):
        await client.send_message(
            chat_id=message.chat_id, text=reply_text, reply_to=message.id
        )


async def auto_change_profile():
    while True:
        first_name = random.choice(settings.NAMES)
        last_name = random.choice(settings.NICKS)
        photo = random.choice(AVATARS) if AVATARS else None
        try:
            await client.change_profile(
                first_name=first_name, last_name=last_name, photo=photo
            )
            print(
                f"Профиль обновлён: {first_name} {last_name}, аватарка: {photo.name if photo else 'нет'}"
            )
        except Exception as e:
            print(f"Ошибка при смене профиля: {e}")
        await asyncio.sleep(60)


async def auto_rejoin_groups():
    while True:
        try:
            current_chats_links = [
                chat.link for chat in client.chats if hasattr(chat, "link")
            ]
            for link in GROUP_LINKS:
                if link not in current_chats_links:
                    print(f"Бота нет в группе {link}, пытаемся вернуться...")
                    try:
                        chat = await client.join_group(link)
                        print(f"Успешно вошли в группу {chat.id}")
                    except Exception as e:
                        print(f"Не удалось войти в группу {link}: {e}")
        except Exception as e:
            print(f"Ошибка проверки групп: {e}")
        await asyncio.sleep(60)


async def auto_join_channels():
    while True:
        try:
            current_channel_links = [
                channel.link for channel in client.channels if hasattr(channel, "link")
            ]
            for link in CHANNEL_LINKS:
                if link not in current_channel_links:
                    print(f"Бота нет в канале {link}, пытаемся присоединиться...")
                    try:
                        channel = await client.join_channel(link)
                        if channel:
                            print(f"Успешно присоединились к каналу {channel.id}")
                        else:
                            print(f"Не удалось присоединиться к каналу {link}")
                    except Exception as e:
                        print(f"Ошибка при join_channel {link}: {e}")
        except Exception as e:
            print(f"Ошибка проверки каналов: {e}")
        await asyncio.sleep(60)


async def main():
    await client.start()
    await client.idle()


if __name__ == "__main__":
    asyncio.run(main())
