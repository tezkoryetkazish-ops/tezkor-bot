“””
Tezkor: Telegram-бот, который открывает Mini App и принимает заказы через кнопку внизу чата.

Установка:
  python -m pip install “python-telegram-bot>=21”

Запуск (по одной команде, каждую с Enter):
  set BOT_TOKEN=новый_токен
  set ADMIN_CHAT_ID=твой_id
  set WEBAPP_URL=https://classy-sundae-3e5cdc.netlify.app
  python bot.py
“””
import json
import os

from telegram import KeyboardButton, ReplyKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

BOT_TOKEN = os.environ[“BOT_TOKEN”]
ADMIN_CHAT_ID = int(os.environ[“ADMIN_CHAT_ID”])
WEBAPP_URL = os.environ[“WEBAPP_URL”]

# Названия и цены должны совпадать с каталогом на сайте.
CATALOG = {
    1: (“Огурцы”, 15000),
    5: (“Молоко 2.5%”, 12000),
    6: (“Сыр”, 25000),
    7: (“Яйца”, 19000),
    8: (“Хлеб”, 3000),
    9: (“Круассан”, 8000),
    10: (“Сок”, 14000),
    11: (“Вода 1.5 л”, 5000),
    12: (“Жидкое мыло”, 17000),
    13: (“Бумажные полотенца”, 11000),
    14: (“Плов”, 35000),
    15: (“Самса”, 7000),
    16: (“Лагман”, 30000),
    17: (“Мороженое пломбир”, 6000),
    18: (“Шоколадное мороженое”, 7000),
}
TIME = {“asap”: “Как можно скорее”, “h1”: “Через 1
