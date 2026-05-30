# app.py
import os
import requests
import time
import re
from threading import Thread
from flask import Flask

BOT_TOKEN = "8798583110:AAHee4EbKO8blaDdHR9cbFj7FMPe1815PHY"
ADMIN_ID = "8115938696"

app = Flask(__name__)

def send_message(chat_id, text):
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        requests.post(url, json={"chat_id": chat_id, "text": text}, timeout=15)
    except:
        pass

def extract_id(text):
    match = re.search(r'tiktok\.com/@[^/]+/video/(\d+)', text)
    return match.group(1) if match else None

def run_bot():
    last_id = 0
    while True:
        try:
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
            r = requests.get(url, params={"timeout": 10, "offset": last_id + 1}, timeout=20)
            if r.status_code == 200:
                for u in r.json().get("result", []):
                    last_id = u["update_id"]
                    msg = u.get("message", {})
                    chat_id = msg.get("chat", {}).get("id")
                    text = msg.get("text", "")
                    if text:
                        vid = extract_id(text)
                        if vid:
                            send_message(chat_id, f"✅ تم استلام بلاغك: {vid}")
                            send_message(ADMIN_ID, f"🚨 بلاغ من {chat_id}\n🎬 {vid}")
            time.sleep(1)
        except:
            time.sleep(5)

@app.route('/')
def home():
    return "Bot is running!"

if __name__ == "__main__":
    Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)