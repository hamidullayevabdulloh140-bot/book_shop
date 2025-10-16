from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

admin_main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Menu")],
        [KeyboardButton(text="Orders")],
        [KeyboardButton(text="Dashboard")],
    ],
    resize_keyboard=True
)

admin_back_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="⬅️ Orqaga")],
    ],
    resize_keyboard=True
)
admin_manu_kb = ReplyKeyboardMarkup(
    keyboard= [
        [KeyboardButton(text="➕ Add")],
        [KeyboardButton(text="📚 All")],
        [KeyboardButton(text="🔙 Back")]
    ],
    resize_keyboard=True
)
