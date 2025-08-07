import requests
import time
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        'chat_id': CHAT_ID,
        'text': text
    }
    requests.post(url, data=data)

def run_bot():
    sent_today = False
    while True:
        now = datetime.now()
        if now.hour == 7 and not sent_today:  # 7 AM
            send_message("🌞 Good Morning!")
            sent_today = True
        elif now.hour != 7:
            sent_today = False
        time.sleep(60)
