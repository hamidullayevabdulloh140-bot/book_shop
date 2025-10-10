from aiogram.types import Message
from aiogram import Router
from aiogram.filters import Command, CommandStart

from buttons import START_TEXT
from buttons import register_kb

user_router = Router()

@user_router.message(CommandStart())
async def start(message:Message):
    await message.answer(START_TEXT, reply_markup=register_kb)