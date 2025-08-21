import telebot

# Cola o token que o BotFather te deu
TOKEN = "8329151386:AAEjt_h3emQQL-quHfZ00a0gT6LsUCuyVNc"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "👑 Oi princesa Pulguinha! O CapetaPulgaBot tá online 💖✨")

@bot.message_handler(func=lambda m: True)
def echo_all(message):
    bot.reply_to(message, f"Você disse: {message.text}")

print("🌸 Bot da Pulguinha tá rodando... vai falar com ele no Telegram 🌸")
bot.infinity_polling()
