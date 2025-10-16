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