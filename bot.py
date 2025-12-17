import telebot
from telebot import types
from datetime import datetime
import random
import json
import os
import threading
import time

# Токен бота
BOT_TOKEN = "8433626658:AAFAuKNDpanb-k8Nr76NLnZSgdgXZi78hks"
bot = telebot.TeleBot(BOT_TOKEN)

# Файлы с данными
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# Файл для хранения chat_id пользователей
USERS_FILE = os.path.join(DATA_DIR, "users.json")

def load_users():
    """Загрузить список пользователей"""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_user(chat_id):
    """Сохранить chat_id пользователя"""
    users = load_users()
    if chat_id not in users:
        users.append(chat_id)
        with open(USERS_FILE, 'w', encoding='utf-8') as f:
            json.dump(users, f)

def load_messages(category):
    """Загрузка сообщений из JSON файла"""
    file_path = os.path.join(DATA_DIR, f"{category}.json")
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def get_random_message(category):
    """Получить случайное сообщение из категории"""
    messages = load_messages(category)
    if messages:
        return random.choice(messages)
    return "Пока нет сообщений в этой категории 😊"

def calculate_time_together():
    """Вычислить время вместе с 13 ноября 2025"""
    start_date = datetime(2025, 11, 13, 0, 0, 0)
    now = datetime.now()
    delta = now - start_date
    
    days = delta.days
    seconds = delta.seconds
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    return f"💕 Мы вместе уже:\n\n{days} дней, {hours} часов, {minutes} минут и {secs} секунд\n\n❤️"

def send_daily_compliment():
    """Отправить ежедневный комплимент всем пользователям"""
    while True:
        now = datetime.now()
        # Отправляем в 10:00 каждый день
        if now.hour == 10 and now.minute == 0:
            users = load_users()
            compliment = get_random_message("daily_compliments")
            for chat_id in users:
                try:
                    bot.send_message(chat_id, f"💝 Доброе утро, любимая!\n\n{compliment}")
                except:
                    pass
            # Ждем 60 секунд чтобы не отправить дважды
            time.sleep(60)
        # Проверяем каждые 30 секунд
        time.sleep(30)

@bot.message_handler(commands=['start'])
def start(message):
    """Главное меню с inline кнопками"""
    save_user(message.chat.id)
    bot.send_message(
        message.chat.id,
        "Привет, любимая! 💖\n\nЯ создал этого бота за 40 минут на чистом Питоне чтобы ты не забывала как много ты для меня значишь ! Выбери любой из пунктов:",
        reply_markup=get_main_menu()
    )

def get_main_menu():
    """Создать главное меню"""
    markup = types.InlineKeyboardMarkup(row_width=1)
    btn1 = types.InlineKeyboardButton("💝 100 причин почему я люблю тебя", callback_data="reasons")
    btn2 = types.InlineKeyboardButton("📸 Наши memories", callback_data="memories")
    btn3 = types.InlineKeyboardButton("⏰ Сколько дней мы вместе", callback_data="days_together")
    btn4 = types.InlineKeyboardButton("💭 Что я думаю о тебе?", callback_data="thoughts")
    btn5 = types.InlineKeyboardButton("🌟 Получить комплимент от Олжа", callback_data="compliment")
    btn6 = types.InlineKeyboardButton("🎵 Песни о тебе", callback_data="songs")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6)
    return markup

def get_back_button():
    """Создать кнопку Назад"""
    markup = types.InlineKeyboardMarkup()
    back_btn = types.InlineKeyboardButton("⬅️ Назад", callback_data="back")
    markup.add(back_btn)
    return markup

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    """Обработка нажатий на кнопки"""
    
    if call.data == "back":
        bot.answer_callback_query(call.id)
        bot.send_message(
            call.message.chat.id,
            "Выбери что хочешь узнать:",
            reply_markup=get_main_menu()
        )
        
    elif call.data == "reasons":
        message = get_random_message("reasons")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"💝 {message}", reply_markup=get_back_button())
        
    elif call.data == "memories":
        message = get_random_message("memories")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"📸 {message}", reply_markup=get_back_button())
        
    elif call.data == "days_together":
        time_message = calculate_time_together()
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, time_message, reply_markup=get_back_button())
        
    elif call.data == "thoughts":
        message = get_random_message("thoughts")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"💭 {message}", reply_markup=get_back_button())
        
    elif call.data == "compliment":
        message = get_random_message("compliment")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"🌟 {message}", reply_markup=get_back_button())
        
    elif call.data == "songs":
        song_url = get_random_message("songs")
        bot.answer_callback_query(call.id)
        bot.send_message(call.message.chat.id, f"🎵 Эта песня напоминает мне о тебе:\n\n{song_url}", reply_markup=get_back_button())

if __name__ == '__main__':
    print("Бот запущен...")
    # Запускаем поток для ежедневных напоминаний
    daily_thread = threading.Thread(target=send_daily_compliment, daemon=True)
    daily_thread.start()
    print("Ежедневные напоминания активированы (каждый день в 10:00)")
    bot.infinity_polling()
