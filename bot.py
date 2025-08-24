import telebot
from telebot import types
import os

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))
UPI_ID = os.getenv("UPI_ID")
UPI_NAME = os.getenv("UPI_NAME")

bot = telebot.TeleBot(TOKEN)

products = {
    "10 DAYS OLD": "₹10",
    "15 DAYS OLD": "₹15",
    "1 MONTH OLD": "₹20",
    "IG CC": "₹60",
    "PAY NOW": "₹50"
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    for item, price in products.items():
        markup.add(types.InlineKeyboardButton(f"{item} - {price}", callback_data=item))
    bot.send_message(message.chat.id,
        "Welcome to INDO IG CC STORE 🇮🇳🔥\n\nChoose your product:",
        reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    item = call.data
    bot.send_message(call.message.chat.id,
        f"You selected: {item}\nPrice: {products[item]}\n\nPay via UPI:\n{UPI_ID} ({UPI_NAME})\n\nSend screenshot after payment ✅")
    bot.send_message(ADMIN_ID, f"New Order: {item}\nFrom: @{call.from_user.username}")

print("Bot running...")
bot.polling()
