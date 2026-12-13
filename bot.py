«»»
Tezkor: Telegram-бот. /start присылает ссылку на сайт; заказы с сайта приходят сюда через Netlify-функцию,
а заказы из старой кнопки Mini App (web_app_data) тоже принимаются.

Установка:
  python -m pip install «python-telegram-bot>=21»

Запуск (по одной команде, каждую с Enter):
  set BOT_TOKEN=новый_токен
  set ADMIN_CHAT_ID=твой_id
  set WEBAPP_URL=https://classy-sundae-3e5cdc.netlify.app
  python bot.py
«»»
import json
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

BOT_TOKEN = os.environ[«BOT_TOKEN»]
ADMIN_CHAT_ID = int(os.environ[«ADMIN_CHAT_ID»])
WEBAPP_URL = os.environ[«WEBAPP_URL»]

# Названия и цены должны совпадать с каталогом на сайте.
CATALOG = {
    1: («Огурцы», 15000),
    5: («Молоко 2.5%», 12000),
    6: («Сыр», 25000),
    7: («Яйца», 19000),
    8: («Хлеб», 3000),
    9: («Круассан», 8000),
    10: («Сок», 14000),
    11: («Вода 1.5 л», 5000),
    12: («Жидкое мыло», 17000),
    13: («Бумажные полотенца», 11000),
    14: («Плов», 35000),
    15: («Самса», 7000),
    16: («Лагман», 30000),
    17: («Мороженое пломбир», 6000),
    18: («Шоколадное мороженое», 7000),
}
TIME = {«asap»: «Как можно скорее», «h1»: «Через 1 час», «h2»: «Через 2 часа»}
PAY = {«cash»: «Наличные», «card»: «Карта»}

def money(n: int) -> str:
    return f»{n:,}».replace(«,», « «) + « сум»

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = InlineKeyboardMarkup(
        [[InlineKeyboardButton(«🛒 Tezkor · Buyurtma / Заказ», url=WEBAPP_URL)]]
    )
    await update.message.reply_text(
        «Xush kelibsiz! Tugmani bosing / Добро пожаловать! Нажмите кнопку, чтобы сделать заказ:»,
        reply_markup=kb,
    )

async def webapp_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        order = json.loads(update.message.web_app_data.data)
    except (json.JSONDecodeError, AttributeError):
        await update.message.reply_text(«Ошибка: не удалось прочитать заказ.»)
        return

    lines = [f»🛒 Новый заказ {order.get(‘id’, ‘’)}», «»]
    lines.append(f»👤 {order.get(‘name’, ‘’)}»)
    lines.append(f»📞 {order.get(‘phone’,
