import os
import telebot

# Environment variable ကနေ token ကိုဖတ်ပါ
API_TOKEN = os.getenv('8331598990:AAHeGLVvLhp_vFAm5XSWwy_56I4Y8gThA18')
if not API_TOKEN:
    raise ValueError("API_TOKEN environment variable is not set")

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Hi there, I am EchoBot deployed on Railway!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

if __name__ == "__main__":
    print("Bot is starting...")
    bot.infinity_polling()