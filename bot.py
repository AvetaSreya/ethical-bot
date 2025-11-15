import os
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import requests

BACKEND_URL = "http://127.0.0.1:8000"  # FastAPI server
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update, context):
    await update.message.reply_text(
        "🔐 Welcome to Ethical Breach Alert Bot!\n"
        "Send me your email to check if it appears in known breach databases."
    )

async def check_email(update, context):
    email = update.message.text

    url = f"{BACKEND_URL}/check/{email}"
    result = requests.get(url).json()

    if result["found"]:
        reply = f"⚠️ ALERT: Your email *{email}* was found in breaches:\n\n"

        for b in result["breaches"]:
            reply += (
                f"- Source: {b['source']}\n"
                f"  Password: {b['password']}\n"
                f"  Date: {b['breach_date']}\n"
                f"  Risk: {b['risk']}\n\n"
            )

        reply += "🔒 Steps to secure yourself:\n• Change your password immediately.\n• Enable 2FA.\n• Avoid reusing passwords."

    else:
        reply = f"✅ Good news: No offline breaches found for {email}!"

    await update.message.reply_text(reply)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_email))

    print("Bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
