"""
Tezkor: Telegram-бот, который открывает Mini App и принимает заказы.

Установка:
  pip install "python-telegram-bot>=21"

Запуск:
  BOT_TOKEN=... ADMIN_CHAT_ID=... WEBAPP_URL=https://your-host/index.html python bot.py

BOT_TOKEN      токен от @BotFather
ADMIN_CHAT_ID  id чата/группы, куда присылать заказы (узнать: написать боту @userinfobot)
WEBAPP_URL     HTTPS-адрес, где лежит index.html (обязателен HTTPS)
"""
import json
import os

from telegram import KeyboardButton, ReplyKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_CHAT_ID = int(os.environ["ADMIN_CHAT_ID"])
WEBAPP_URL = os.environ["WEBAPP_URL"]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = ReplyKeyboardMarkup(
        [[KeyboardButton("🛒 Tezkor · Buyurtma / Заказ", web_app=WebAppInfo(url=WEBAPP_URL))]],
        resize_keyboard=True,
    )
    await update.message.reply_text(
        "Xush kelibsiz! Tugmani bosing / Добро пожаловать! Нажмите кнопку:",
        reply_markup=kb,
    )


async def webapp_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        order = json.loads(update.message.web_app_data.data)
    except (json.JSONDecodeError, AttributeError):
        await update.message.reply_text("Ошибка: не удалось прочитать заказ.")
        return

    lines = [f"🛒 Новый заказ / Новый заказ"]
    lines.append(f"👤 {order['name']}  📞 {order['phone']}")
    lines.append(f"🏠 {order['addr']}")
    p = order["point"]
    lines.append(f"📍 https://maps.google.com/?q={p['lat']},{p['lng']}")
    pay = {"cash": "Наличные", "card": "Карта"}.get(order["pay"], order["pay"])
    lines.append(f"💳 {pay}")
    lines.append("")
    for it in order["items"]:
        lines.append(f"• товар #{it['id']} × {it['qty']}")
    lines.append(f"\nИтого / Jami: {order['total']:,} сум".replace(",", " "))

    await context.bot.send_message(chat_id=ADMIN_CHAT_ID, text="\n".join(lines))
    await update.message.reply_text("✅ Заказ принят! / Buyurtma qabul qilindi!")


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, webapp_data))
    app.run_polling()


if __name__ == "__main__":
    main()
