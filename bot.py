import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

from database import init_db, user_exists, add_user

BOT_TOKEN = "8084401062:AAHDSjT3KC4kkt4P3mFvGsrz8FFk1DTerlg"

NEW_USER_TEXT = (
    "WELCOME, Jangchi.\n\n"
    "Bu yopiq Club.\n"
    "Senga 7 kunlik sinov berildi.\n\n"
    "Qoidalar oddiy:\n"
    "- har kuni vazifa bo‘ladi\n"
    "- bajarmasang, kirish yopiladi\n\n"
    "Qaror qabul qil, boshlaymiz."
)

OLD_USER_TEXT = (
    "ACTIVE.\n\n"
    "Sinov muddati davom etyapti.\n"
    "Bugungi vazifani kut."
)

async def start_handler(message: Message):
    user_id = message.from_user.id

    exists = await user_exists(user_id)

    if not exists:
        await add_user(user_id)
        await message.answer(NEW_USER_TEXT)
    else:
        await message.answer(OLD_USER_TEXT)

async def main():
    await init_db()  # 🔥 ENG MUHIM QATOR – BIRINCHI

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.message.register(start_handler, CommandStart())

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
