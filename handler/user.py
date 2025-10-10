from aiogram.types import Message, ReplyKeyboardRemove
from aiogram import Router, F
from aiogram.filters import Command, CommandStart

from buttons import START_TEXT
from buttons import register_kb, phone_kb
from states import Register, FSMContext
from filter import is_valid_name, is_valid_phone

user_router = Router()

@user_router.message(CommandStart())
async def start(message:Message):
    await message.answer(START_TEXT, reply_markup=register_kb)


@user_router.message(F.text =="💾 Ro'yxatdan o'tish")
async def start_register(message:Message, state:FSMContext):
    await state.set_state(Register.name)
    await message.answer(text="✍️ Iltimos, to‘liq ismingizni kiriting.\n\n"
    "👤 Masalan: Azizbek Karimov", reply_markup=ReplyKeyboardRemove())


@user_router.message(Register.name)
async def get_name(message:Message, state:FSMContext):
    if is_valid_name(message.text):
        await state.update_data(name= message.text)
        await state.set_state(Register.phone)
        await message.answer(text="📲 Telefon raqamingizni kiriting:\n Masalan: +998901234567 \n To‘g‘ri raqam kiritilganiga ishonch hosil qiling 👇", reply_markup=phone_kb    )
    else:    
        await message.answer("Iltimos, To'g'ri farmatda kiriting:")


@user_router.message(Register.phone)
async def get_phone(message:Message, state:FSMContext):
    phone = None
    if message.contact:
        phone = message.contact.phone_number
    else:
        if is_valid_phone(message.text):
            phone = message.text
        else:
            await message.answer("Iltimos, To'g'ri farmatda kiriting:")
    if phone:
        await state.update_data(phone=phone)