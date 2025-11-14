import telebot

# ======= تنظیمات =======
TOKEN = "8586521265:AAG6y5pEFnK1Ff5jXWvLTflv-BgAQpwyxOM"  # توکن ربات
ADMIN_ID = 1403215847  # آیدی عددی خودت
# =======================

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda m: True)
def forward_to_admin(message):
    try:
        # فوروارد پیام به ادمین
        bot.forward_message(ADMIN_ID, message.chat.id, message.id)
        print(f"پیام از {message.from_user.id} دریافت و فوروارد شد.")
    except Exception as e:
        print("خطا:", e)

print("Bot is running...")
bot.infinity_polling()
