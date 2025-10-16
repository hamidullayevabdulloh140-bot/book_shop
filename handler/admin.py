from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from buttons import *
from database import is_admin, get_all_users

admin_router = Router()


@admin_router.message(Command("admin"))
async def admin_start(message: Message):
    user = is_admin(message.from_user.id)
    if user:
        await message.answer("✅ Admin panelga xush kelibsiz!", reply_markup=admin_main_kb)
    else:
        await message.answer("❌ Siz admin emassiz.")


@admin_router.message(F.text == "Menu")
async def send_menu(message: Message):
    await message.answer(ADMIN_MENU_TEXT, reply_markup=admin_manu_kb)


@admin_router.message(F.text == "📤 Xabar yuborish")
async def send_broadcast_start(message: Message):
    await message.answer("✍️ Yubormoqchi bo‘lgan xabaringizni kiriting:", reply_markup=admin_back_kb)


@admin_router.message(F.text == "⬅️ Orqaga")
async def back_to_admin_menu(message: Message):
    await message.answer("🔙 Admin panelga qaytdingiz.", reply_markup=admin_main_kb)



