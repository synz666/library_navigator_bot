import json
from aiogram import Bot, Dispatcher, executor, types

# Токен Telegram-бота
TOKEN = "8308722001:AAGWmKs_ckMgnXJ9EAVHTkn55I_EK4qhAyc"

# Ініціалізація бота та диспетчера
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# Завантаження даних з JSON-файлу
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Обробка команди /start та відображення головного меню
@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    # Створення клавіатури з кнопками
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("📅 Графік роботи", "📍 Контакти")
    keyboard.add("🧭 Відділи", "❓ FAQ")
    keyboard.add("ℹ️ Правила")

    # Вітальне повідомлення
    await message.answer(
        "Вітаю! 👋\n"
        "Я Telegram-бот «Навігатор бібліотеки» 📚\n\n"
        "Оберіть потрібний розділ:",
        reply_markup=keyboard
    )

# Обробка кнопки «Графік роботи»
@dp.message_handler(lambda m: m.text == "📅 Графік роботи")
async def work_time(message: types.Message):
    await message.answer(data["work_time"])

# Обробка кнопки «Контакти»
@dp.message_handler(lambda m: m.text == "📍 Контакти")
async def contacts(message: types.Message):
    c = data["contacts"]
    await message.answer(
        f"📍 Адреса: {c['address']}\n"
        f"📞 Телефон: {c['phone']}\n"
        f"✉️ Email: {c['email']}"
    )

# Обробка кнопки «Відділи»
@dp.message_handler(lambda m: m.text == "🧭 Відділи")
async def departments(message: types.Message):
    text = "🧭 Відділи бібліотеки:\n\n"
    for name, desc in data["departments"].items():
        text += f"🔹 {name}\n{desc}\n\n"
    await message.answer(text)

# Обробка кнопки «FAQ»
@dp.message_handler(lambda m: m.text == "❓ FAQ")
async def faq(message: types.Message):
    text = "❓ Часті питання:\n\n"
    for q, a in data["faq"].items():
        text += f"🔹 {q}\n➡️ {a}\n\n"
    await message.answer(text)

# Обробка кнопки «Правила»
@dp.message_handler(lambda m: m.text == "ℹ️ Правила")
async def rules(message: types.Message):
    await message.answer("ℹ️ Правила користування:\n\n" + data["rules"])

# Обробка повідомлень, які не відповідають кнопкам меню
@dp.message_handler()
async def unknown(message: types.Message):
    await message.answer("❗ Будь ласка, скористайтесь кнопками меню.")

# Запуск бота
if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
