from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from environs import Env

import logging
import asyncio
from database import *

env = Env()
env.read_env()
Token = env.str("TOKEN")
dp = Dispatcher()
@dp.message(CommandStart())
async def start(message:Message):
    text = (
        f"👋 Assalomu alaykum, {message.from_user.first_name}!\n\n"
        "🤖 Men sizga yordam beradigan botman.\n"
        "Mendan foydalanish uchun quyidagi buyruqlardan foydalanishingiz mumkin:\n\n"
        "🧰 /help – yordam olish\n"
        "ℹ️ /about – bot haqida\n"
        "📋 /menu – xizmatlar ro‘yxati\n"
        "❓ Savollaringiz bo‘lsa bemalol yozishingiz mumkin."
    )
    await message.answer(text)

async def main():
    bot = Bot(token=Token)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())