import telebot, re, time

# 🔑 توکن رباتت را اینجا بذار
TOKEN = "8222542666:AAEL2QvJ496DIHXBT4qdZIeCJUh9dHEGSBE"
bot = telebot.TeleBot(TOKEN)

# 👋 پیام خوش‌آمدگویی
@bot.message_handler(content_types=['new_chat_members'])
def welcome(message):
    for member in message.new_chat_members:
        bot.reply_to(message, f"خوش اومدی {member.first_name} 🌹")

# 🚫 حذف لینک‌ها
@bot.message_handler(func=lambda message: True, content_types=['text'])
def delete_links(message):
    link_pattern = r"(https?://\S+|t\.me/\S+|www\.\S+)"
    if re.search(link_pattern, message.text):
        try:
            bot.delete_message(message.chat.id, message.message_id)
            bot.send_message(message.chat.id, f"{message.from_user.first_name} لطفاً لینک نفرست 🚫")
        except Exception as e:
            print("❌ خطا در حذف:", e)

# 🔄 اجرای مداوم
while True:
    try:
        print("🤖 ربات روشن است...")
        bot.polling(none_stop=True, timeout=60)
    except Exception as e:
        print("❌ خطا:", e)
        time.sleep(5)
