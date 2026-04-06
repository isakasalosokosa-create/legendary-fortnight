import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, FSInputFile
from aiogram.enums import ContentType
from aiogram import F

TOKEN = "8627423530:AAHTF5TsJZbnO1izj9JySx3Xn3DeTLl2dYQ"
ADMIN_ID = 8283653320

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- ПЕРЕМЕННЫЕ ---
user_states = {}
users = set()
questions_count = 0
answered_count = 0
announce_count = 0
bot_active = True  # Работает ли бот

# --- КНОПКИ ---
def main_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✏️ Написать вопрос 📝", callback_data="ask")],
        [InlineKeyboardButton(text="📊 Статистика бота", callback_data="stats")],
        [InlineKeyboardButton(text="🔐 Админ панель", callback_data="admin_panel")]
    ])

def admin_panel_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📢 Объявить", callback_data="start_announce")],
        [InlineKeyboardButton(text="📊 Статистика", callback_data="admin_stats")],
        [InlineKeyboardButton(text="🤖 Бот", callback_data="bot_info")],
        [InlineKeyboardButton(text="◀️ Назад в меню", callback_data="back")]
    ])

def back_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back")]
    ])

def back_to_admin_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_admin")]
    ])

def confirm_announce_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Продолжить", callback_data="confirm_announce")],
        [InlineKeyboardButton(text="❌ Отменить", callback_data="cancel_announce")]
    ])

def bot_control_keyboard(is_active: bool):
    if is_active:
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="⏸️ Остановить", callback_data="stop_bot")],
            [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_admin")]
        ])
    else:
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="▶️ Запустить", callback_data="start_bot")],
            [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_admin")]
        ])

# --- START ---
@dp.message(F.text == "/start")
async def start(message: types.Message):
    users.add(message.from_user.id)
    user_states[message.chat.id] = "idle"

    photo = FSInputFile("Start.jpg")

    text = (
        "👋 Приветствуем!\n\n"
        "Это обратная связь с NullSector_Connection\n\n"
        "📌 Пишите сюда свои вопросы\n"
        "Нажмите кнопку ниже 👇\n\n"
        "━━━━━━━━━━━━━━━\n"
        "⏳ Ответ: 5–10 минут\n"
        "📩 Отвечает администратор"
    )

    await message.answer_photo(photo, caption=text, reply_markup=main_keyboard())

# --- НАПИСАТЬ ВОПРОС ---
@dp.callback_query(F.data == "ask")
async def ask(callback: types.CallbackQuery):
    if not bot_active and callback.from_user.id != ADMIN_ID:
        await callback.answer("⏸️ Бот приостановлен, подождите пожалуйста", show_alert=True)
        return
    
    user_states[callback.from_user.id] = "waiting_question"

    photo = FSInputFile("nas.jpg")

    await callback.message.answer_photo(
        photo,
        caption="📝 Напишите свой вопрос или отправьте фото/видео/голосовое/стикер 👇"
    )
    await callback.answer()

# --- ПОЛЬЗОВАТЕЛЬСКАЯ СТАТИСТИКА ---
@dp.callback_query(F.data == "stats")
async def stats(callback: types.CallbackQuery):
    text = (
        "📊 Статистика бота\n"
        "━━━━━━━━━━━━━━━\n\n"
        f"👥 Пользователей: {len(users)}\n"
        f"📝 Вопросов: {questions_count}"
    )

    await callback.message.answer(text, reply_markup=back_keyboard())
    await callback.answer()

# --- НАЗАД В ГЛАВНОЕ МЕНЮ ---
@dp.callback_query(F.data == "back")
async def back(callback: types.CallbackQuery):
    photo = FSInputFile("Start.jpg")

    await callback.message.answer_photo(
        photo,
        caption="🏠 Главное меню",
        reply_markup=main_keyboard()
    )
    await callback.answer()

# --- НАЗАД В АДМИН ПАНЕЛЬ ---
@dp.callback_query(F.data == "back_to_admin")
async def back_to_admin(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    await callback.message.answer(
        f"👋 Здравствуйте, {callback.from_user.first_name}\n\n"
        "• тут вы сможете управлять ботом\n"
        "• нажми на кнопки ниже",
        reply_markup=admin_panel_keyboard()
    )
    await callback.answer()

# --- АДМИН ПАНЕЛЬ ---
@dp.callback_query(F.data == "admin_panel")
async def admin_panel(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Вы не админ бота", show_alert=True)
        return
    
    await callback.message.answer(
        f"👋 Здравствуйте, {callback.from_user.first_name}\n\n"
        "• тут вы сможете управлять ботом\n"
        "• нажми на кнопки ниже",
        reply_markup=admin_panel_keyboard()
    )
    await callback.answer()

# --- АДМИН СТАТИСТИКА ---
@dp.callback_query(F.data == "admin_stats")
async def admin_stats(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    text = (
        "📊 Стата бота 🤖\n\n"
        f"👥 Пользователей: {len(users)}\n"
        f"📝 Вопросов: {questions_count}\n\n"
        "💎 Админские:\n"
        f"├ 📨 Отвечено: {answered_count}\n"
        f"└ 📢 Объявлено: {announce_count}"
    )
    
    await callback.message.answer(text, reply_markup=back_to_admin_keyboard())
    await callback.answer()

# --- НАСТРОЙКИ БОТА ---
@dp.callback_query(F.data == "bot_info")
async def bot_info(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    status = "✅ Работает" if bot_active else "⏸️ Остановлен"
    
    text = (
        "🤖 Настройки бота 🤖\n\n"
        f"Статус: {status}\n\n"
        "Останови или продолжи работу бота"
    )
    
    await callback.message.answer(text, reply_markup=bot_control_keyboard(bot_active))
    await callback.answer()

# --- ОСТАНОВИТЬ БОТА ---
@dp.callback_query(F.data == "stop_bot")
async def stop_bot(callback: types.CallbackQuery):
    global bot_active
    
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    bot_active = False
    
    text = (
        "🤖 Настройки бота 🤖\n\n"
        "Статус: ⏸️ Остановлен\n\n"
        "Останови или продолжи работу бота"
    )
    
    await callback.message.edit_text(text, reply_markup=bot_control_keyboard(bot_active))
    await callback.answer("⏸️ Бот остановлен")

# --- ЗАПУСТИТЬ БОТА ---
@dp.callback_query(F.data == "start_bot")
async def start_bot(callback: types.CallbackQuery):
    global bot_active
    
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    bot_active = True
    
    text = (
        "🤖 Настройки бота 🤖\n\n"
        "Статус: ✅ Работает\n\n"
        "Останови или продолжи работу бота"
    )
    
    await callback.message.edit_text(text, reply_markup=bot_control_keyboard(bot_active))
    await callback.answer("✅ Бот запущен")

# --- НАЧАТЬ ОБЪЯВЛЕНИЕ ---
@dp.callback_query(F.data == "start_announce")
async def start_announce(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    user_states[ADMIN_ID] = "waiting_announce_content"
    
    await callback.message.answer(
        "📢 Отправьте текст с фото или без 📢\n\n"
        "• с фото или без\n"
        "• с видео или без\n"
        "• со стикером или без\n\n"
        "Напишите текст или отправьте медиа 📃"
    )
    await callback.answer()

# --- ОТМЕНИТЬ ОБЪЯВЛЕНИЕ ---
@dp.callback_query(F.data == "cancel_announce")
async def cancel_announce(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        return
    
    user_states[ADMIN_ID] = "idle"
    await callback.message.answer("❌ Объявление отменено", reply_markup=admin_panel_keyboard())
    await callback.answer()

# --- ПОДТВЕРДИТЬ ОБЪЯВЛЕНИЕ ---
@dp.callback_query(F.data == "confirm_announce")
async def confirm_announce(callback: types.CallbackQuery):
    global announce_count
    
    if callback.from_user.id != ADMIN_ID:
        return
    
    data = user_states.get(ADMIN_ID)
    if not isinstance(data, dict):
        return
    
    content_type = data.get("type")
    content = data.get("content")
    
    msg = await callback.message.answer("🕜 Отправляю объявление 0%")
    
    sent = 0
    for i, user in enumerate(users):
        try:
            if content_type == "text":
                await bot.send_message(user, f"📢 Объявление:\n\n{content}")
            elif content_type == "photo":
                await bot.send_photo(user, content, caption=f"📢 Объявление:\n\n{data.get('caption', '')}")
            elif content_type == "video":
                await bot.send_video(user, content, caption=f"📢 Объявление:\n\n{data.get('caption', '')}")
            elif content_type == "sticker":
                await bot.send_sticker(user, content)
                if data.get('caption'):
                    await bot.send_message(user, f"📢 Объявление:\n\n{data.get('caption')}")
            elif content_type == "voice":
                await bot.send_voice(user, content, caption=f"📢 Объявление:\n\n{data.get('caption', '')}")
            
            sent += 1
            
            # Обновляем прогресс каждые 10%
            percent = int((i + 1) / len(users) * 100)
            if percent % 10 == 0:
                try:
                    await msg.edit_text(f"🕜 Отправляю объявление {percent}%")
                except:
                    pass
        except:
            pass
    
    announce_count += 1
    
    await msg.edit_text(f"📢 Текст отправлен\n\nОтправлено: {sent}")
    
    # Кнопки после отправки
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="◀️ Назад в меню", callback_data="back")],
        [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_admin")]
    ])
    await callback.message.answer("✅ Готово!", reply_markup=kb)
    
    user_states[ADMIN_ID] = "idle"
    await callback.answer()

# --- ПРИЁМ СООБЩЕНИЙ ОТ ПОЛЬЗОВАТЕЛЕЙ ---
@dp.message()
async def handle_message(message: types.Message):
    global questions_count, answered_count
    
    user_id = message.from_user.id
    users.add(user_id)
    
    # --- ПРОВЕРКА: ОСТАНОВЛЕН ЛИ БОТ ---
    if not bot_active and user_id != ADMIN_ID:
        await message.answer("⏸️ Приостановлено, подождите пожалуйста")
        return
    
    state = user_states.get(user_id)
    
    # --- АДМИН ОТВЕЧАЕТ ПОЛЬЗОВАТЕЛЮ ---
    if user_id == ADMIN_ID and isinstance(state, dict) and "reply_to" in state:
        target = state["reply_to"]
        
        # Отправляем ответ (любой тип контента)
        if message.text:
            await bot.send_message(target, f"📝 Админ ответил:\n\n💬 {message.text}")
        elif message.photo:
            await bot.send_photo(target, message.photo[-1].file_id, caption=f"📝 Админ ответил:\n\n💬 {message.caption or ''}")
        elif message.video:
            await bot.send_video(target, message.video.file_id, caption=f"📝 Админ ответил:\n\n💬 {message.caption or ''}")
        elif message.sticker:
            await bot.send_sticker(target, message.sticker.file_id)
            await bot.send_message(target, f"📝 Админ ответил стикером")
        elif message.voice:
            await bot.send_voice(target, message.voice.file_id, caption=f"📝 Админ ответил голосовым")
        
        answered_count += 1
        await message.answer("✅ Ответ отправлен")
        user_states[user_id] = "idle"
        return
    
    # --- АДМИН ОТПРАВЛЯЕТ КОНТЕНТ ДЛЯ ОБЪЯВЛЕНИЯ ---
    if user_id == ADMIN_ID and user_states.get(ADMIN_ID) == "waiting_announce_content":
        # Сохраняем контент
        data = {}
        
        if message.text:
            data = {"type": "text", "content": message.text}
        elif message.photo:
            data = {"type": "photo", "content": message.photo[-1].file_id, "caption": message.caption or ""}
        elif message.video:
            data = {"type": "video", "content": message.video.file_id, "caption": message.caption or ""}
        elif message.sticker:
            data = {"type": "sticker", "content": message.sticker.file_id, "caption": message.caption or ""}
        elif message.voice:
            data = {"type": "voice", "content": message.voice.file_id, "caption": message.caption or ""}
        else:
            await message.answer("❌ Неподдерживаемый тип файла")
            return
        
        user_states[ADMIN_ID] = data
        
        # Предпросмотр
        preview_text = "✅ Вы написали:\n\n"
        if message.text:
            preview_text += message.text
        elif message.caption:
            preview_text += message.caption
        else:
            preview_text += "[Медиафайл]"
        
        await message.answer(preview_text, reply_markup=confirm_announce_keyboard())
        return
    
    # --- ПОЛЬЗОВАТЕЛЬ ОТПРАВЛЯЕТ ВОПРОС ---
    if user_id != ADMIN_ID:
        if user_states.get(user_id) != "waiting_question":
            await message.answer("⚠️ Сначала нажми кнопку «Написать вопрос 📝»")
            return
        
        questions_count += 1
        
        # Отправляем админу вопрос с кнопкой ответа
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Ответить", callback_data=f"reply_{user_id}")]
        ])
        
        # Формируем сообщение админу в зависимости от типа контента
        admin_text = f"📩 Игрок {user_id} отправил вопрос:\n\n"
        
        if message.text:
            await bot.send_message(ADMIN_ID, admin_text + message.text, reply_markup=kb)
        elif message.photo:
            await bot.send_photo(ADMIN_ID, message.photo[-1].file_id, caption=admin_text + (message.caption or ""), reply_markup=kb)
        elif message.video:
            await bot.send_video(ADMIN_ID, message.video.file_id, caption=admin_text + (message.caption or ""), reply_markup=kb)
        elif message.sticker:
            await bot.send_sticker(ADMIN_ID, message.sticker.file_id)
            await bot.send_message(ADMIN_ID, admin_text + "[Стикер]", reply_markup=kb)
        elif message.voice:
            await bot.send_voice(ADMIN_ID, message.voice.file_id, caption=admin_text + "[Голосовое сообщение]", reply_markup=kb)
        else:
            await message.answer("❌ Неподдерживаемый тип файла")
            user_states[user_id] = "idle"
            return
        
        await message.answer("✅ Вопрос отправлен")
        user_states[user_id] = "idle"
        return

# --- ОТВЕТИТЬ ПОЛЬЗОВАТЕЛЮ ---
@dp.callback_query(F.data.startswith("reply_"))
async def admin_reply(callback: types.CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        await callback.answer("❌ Нет доступа", show_alert=True)
        return
    
    target = int(callback.data.split("_")[1])
    user_states[ADMIN_ID] = {"reply_to": target}
    
    await callback.message.answer(f"✏️ Напиши ответ для {target}\n(можно отправить текст, фото, видео, стикер, голосовое)")
    await callback.answer()

# --- ЗАПУСК ---
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())