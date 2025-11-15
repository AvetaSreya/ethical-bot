from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from .database import Base, engine, SessionLocal
from .telegram_bot import run_telegram_bot
from .breach_checker import check_breach
from .models import User
import telegram
import os

Base.metadata.create_all(bind=engine)

app = FastAPI()
bot = telegram.Bot(token=os.getenv("TELEGRAM_BOT_TOKEN"))

def scheduled_breach_scan():
    session = SessionLocal()
    users = session.query(User).all()
    for user in users:
        breaches = check_breach(user.email)
        if breaches:
            msg = f"⚠️ Breach found for {user.email}\n\n"
            for b in breaches:
                msg += f"- {b['Name']} ({b['BreachDate']})\n"
            bot.send_message(chat_id=user.telegram_chat_id, text=msg)

scheduler = BackgroundScheduler()
scheduler.add_job(scheduled_breach_scan, "interval", hours=6)
scheduler.start()

@app.get("/")
def home():
    return {"message": "Ethical Breach Alert Bot Running!"}
