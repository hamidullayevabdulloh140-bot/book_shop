from aiogram.types import Message, ReplyKeyboardRemove
from aiogram import Router, F
from aiogram.filters import CommandStart

from buttons import *
from states import Register
from aiogram.fsm.context import FSMContext  
from filter import is_valid_name, is_valid_phone
from database import is_register_by_chat_id, save_table

user_router = Router()

@user_router.message(CommandStart())
async def start(message: Message):
    if is_register_by_chat_id(message.from_user.id):
        await message.answer(REGISTER_FINISH_TEXT, reply_markup=register_finish_kb)
    else:
        await message.answer(START_TEXT, reply_markup=register_kb)

@user_router.message(F.text == "💾 Ro'yxatdan o'tish")
async def start_register(message: Message, state: FSMContext):
    await state.set_state(Register.name)
    await message.answer(
        text=(
            "✍️ Iltimos, to‘liq ismingizni kiriting.\n\n"
            "👤 Masalan: Azizbek Karimov"
        ),
        reply_markup=ReplyKeyboardRemove()
    )

@user_router.message(Register.name)
async def get_name(message: Message, state: FSMContext):
    if is_valid_name(message.text):
        await state.update_data(name=message.text)
        await state.set_state(Register.phone)
        await message.answer(
            text=(
                "📲 Endi telefon raqamingizni kiriting yoki pastdagi tugma orqali yuboring.\n\n"
                "Masalan: +998901234567\n"
                "To‘g‘ri raqam kiritilganiga ishonch hosil qiling 👇"
            ),
            reply_markup=phone_kb
        )
    else:
        await message.answer(
            "⚠️ Iltimos, ismingizni to‘g‘ri formatda kiriting!\n"
            "Masalan: Azizbek Karimov"
        )

@user_router.message(Register.phone)
async def get_phone(message: Message, state: FSMContext):
    phone = None

    if message.contact:
        phone = message.contact.phone_number
    elif is_valid_phone(message.text):
        phone = message.text
    else:
        await message.answer(
            "⚠️ Iltimos, telefon raqamingizni to‘g‘ri formatda kiriting.\nMasalan: +998901234567"
        )
        return

    if phone:
        data = await state.get_data()
        data["phone"] = phone
        await state.clear()

        save_table(
            chat_id=message.from_user.id,
            fullname=data["name"],
            phone=data["phone"],
            username=message.from_user.username
        )

        await message.answer(REGISTER_FINISH_TEXT, reply_markup=register_finish_kb)

@user_router.message(F.text == "🗂 Menu")
async def get_menu(message: Message):
    await message.answer(MENU_TEXT, reply_markup=menu_kb)

@user_router.message(F.text == "🔍 Search")
async def get_search(message: Message):
    await message.answer(SEARCH_TEXT, reply_markup=search_ib)

@user_router.message(F.text == "⬅️ Back")
async def get_back(message: Message):
    await message.answer(REGISTER_FINISH_TEXT, reply_markup=register_finish_kb)
