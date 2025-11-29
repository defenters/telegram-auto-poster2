import telebot
import schedule
import time
from datetime import datetime

# Твой токен
BOT_TOKEN = '8572187587:AAHQq_8Abh-3UZQ4UFUvp6oINbbN_6fbEcs'
'
CHAT_ID = '3280314936'  # или ID канала

bot = telebot.TeleBot(BOT_TOKEN)

# Список постов (можно расширить)
posts = [
    "Пост 1: Как работают нейросети?",
    "Пост 2: Самый простой способ начать учиться ИИ",
    "Пост 3: Почему боты — это круто?"
]

post_index = 0

def send_post():
    global post_index
    if post_index < len(posts):
        bot.send_message(CHAT_ID, posts[post_index])
        print(f"[{datetime.now()}] Отправлен пост: {posts[post_index]}")
        post_index += 1
    else:
        print("Все посты отправлены!")

# Расписание: 2 поста в день в 10:00 и 18:00
schedule.every().day.at("10:00").do(send_post)
schedule.every().day.at("18:00").do(send_post)

# Бесконечный цикл
while True:
    schedule.run_pending()
    time.sleep(60)  # проверять каждую минуту