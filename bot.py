from logic import generate_image
import telebot
from config import TOKEN

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.reply_to(message, "Привет я BotGenerateImage. Помогу воплотить любые твои идеи в красивые картинки.")


@bot.message_handler(func=lambda message: True)
def generate_image(message):
    prompt = message.text
    _, image = generate_image(prompt)
    with open(image, "rb")as photo:
        bot.send_photo(message.chat.id, photo)

bot.polling()