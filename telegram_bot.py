from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from .database import SessionLocal
from .models import User
from .utils import hash_email
import os
from dotenv import load_dotenv
load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome! Send /register your_email to get breach alerts.")

async def register(update: Update, context: ContextTypes.DEFAULT_TYPE):
    session = SessionLocal()
    email = context.args[0]
    hashed = hash_email(email)
    chat_id = update.message.chat_id

    user = User(email=email, hashed_email=hashed, telegram_chat_id=str(chat_id))
    session.add(user)
    session.commit()

    await update.message.reply_text("Email registered! You will get alerts.")

def run_telegram_bot():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("register", register))
    app.run_polling()
