# bot_flask_keep_alive.py
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, ConversationHandler, MessageHandler, filters
from flask import Flask
import threading
import os

# ======================
# Fayl bilan ishlash
# ======================
password_file = "password.txt"

def read_password():
    if not os.path.exists(password_file):
        with open(password_file, "w") as f:
            f.write("1234")  # default password
    with open(password_file, "r") as f:
        return f.read().strip()

def update_password(new_pass):
    with open(password_file, "w") as f:
        f.write(new_pass)
    return f"Parol yangilandi: {new_pass}"

# ======================
# Faqat sizning Telegram ID’ingiz
# ======================
ALLOWED_USER_ID = 7669900062  # <-- o'z ID'ingiz

# ======================
# Konversation state
# ======================
ASK_NEW_PASSWORD = 1

# ======================
# Bosh menyu inline tugmalari
# ======================
def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("✅ Hozirgi parolni ko‘rish", callback_data="show_pass")],
        [InlineKeyboardButton("✏️ Parolni yangilash", callback_data="update_pass")]
    ]
    return InlineKeyboardMarkup(keyboard)

# ======================
# Bot komandasi
# ======================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    if user_id != ALLOWED_USER_ID:
        await update.message.reply_text("❌ Siz botdan foydalanishga ruxsatga ega emassiz!")
        return
    await update.message.reply_text("Dorixona parolini boshqarish:", reply_markup=main_menu_keyboard())

# ======================
# Callback query
# ======================
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    if user_id != ALLOWED_USER_ID:
        await query.answer()
        await query.edit_message_text("❌ Siz botdan foydalanishga ruxsatga ega emassiz!")
        return

    await query.answer()

    if query.data == "show_pass":
        keyboard = [[InlineKeyboardButton("🔙 Orqaga", callback_data="back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"Hozirgi parol: {read_password()}", reply_markup=reply_markup)
    elif query.data == "update_pass":
        await query.edit_message_text("Iltimos yangi parolni yuboring:")
        return ASK_NEW_PASSWORD
    elif query.data == "back":
        await query.edit_message_text("Dorixona parolini boshqarish:", reply_markup=main_menu_keyboard())

# ======================
# Yangi parol qabul qilish
# ======================
async def new_password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    if user_id != ALLOWED_USER_ID:
        await update.message.reply_text("❌ Siz botdan foydalanishga ruxsatga ega emassiz!")
        return ConversationHandler.END

    new_pass = update.message.text.strip()
    if not new_pass:
        await update.message.reply_text("Parol bo‘sh bo‘lishi mumkin emas, qayta yuboring:")
        return ASK_NEW_PASSWORD
    msg = update_password(new_pass)
    await update.message.reply_text(msg, reply_markup=main_menu_keyboard())
    return ConversationHandler.END

# ======================
# Cancel
# ======================
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Amal bekor qilindi.", reply_markup=main_menu_keyboard())
    return ConversationHandler.END

# ======================
# Flask server (keep_alive)
# ======================
app_flask = Flask("")

@app_flask.route("/")
def home():
    return "Bot ishlamoqda ✅"

def keep_alive():
    threading.Thread(target=lambda: app_flask.run(host="0.0.0.0", port=8080)).start()

# ======================
# Botni ishga tushirish
# ======================
def run_telegram_bot():
    TOKEN = "8438086917:AAGOjBpc4DhdqrENiBX3ipUnoGNyiVKt-IY"  # o'z tokeningiz
    application = ApplicationBuilder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(button_handler, pattern="update_pass")],
        states={ASK_NEW_PASSWORD: [MessageHandler(filters.TEXT & ~filters.COMMAND, new_password)]},
        fallbacks=[CommandHandler("cancel", cancel)],
        per_user=True
    )

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler, pattern="show_pass|back"))
    application.add_handler(conv_handler)

    print("Bot ishga tushdi...")
    application.run_polling()

# ======================
# Flask va botni birga ishga tushirish
# ======================
if __name__ == "__main__":
    keep_alive()            # Replit-da bot 24/7 ishlashi uchun Flask server
    run_telegram_bot()
