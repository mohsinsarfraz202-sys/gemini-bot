import telebot
import google.generativeai as genai

# ==========================================
# 👇 BAS YAHAN APNI KEYS EK BAAR DAAL DEIN 👇
# ==========================================
TELEGRAM_TOKEN = "8783772566:AAGs5PQHMVOOY-UoOeiN9xgxU5dLcZFgu78"
GEMINI_API_KEY = "AQ.Ab8RN6Ibovh_0txB87L32R1VNkyUHZEXzuFnMIv_6i2H-y8_kQ"
# ==========================================

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Salam! Main Gemini AI bot hon. Poochein kya poochna hai?")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        bot.send_chat_action(message.chat.id, 'typing')
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, f"Error: {str(e)}")

bot.infinity_polling()
      
