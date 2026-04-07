from flask import Flask
import threading
import time
import requests
from datetime import datetime

# ---------------- KEEP ALIVE ----------------
app = Flask(__name__)

@app.route("/")
def home():
    return "Bot online ✅"

def keep_alive():
    app.run(host="0.0.0.0", port=8080)

# ---------------- CONFIG ----------------
WEBHOOK_URL = "https://discord.com/api/webhooks/1490714958273581248/YphBu8Dek4N_aL-ZzZHOKUnmLUYz9B3GWDw5epbApu17VYVOurO8pnj-dKEHvNW4aIWM"

# ---------------- SEND DISCORD ----------------
def send_discord():
    now = datetime.now().strftime("%H:%M:%S | %d/%m/%Y")

    data = {
        "content": "",  # 👉 muốn ping thì ghi "@everyone"
        "embeds": [
            {
                "title": "🤖 Bot đang hoạt động",
                "description": f"⏰ Thời gian: {now}",
                "color": 5763719,
                "footer": {
                    "text": "Bot chạy ổn định 24/7 🚀"
                }
            }
        ]
    }

    try:
        res = requests.post(WEBHOOK_URL, json=data, timeout=10)
        if res.status_code in [200, 204]:
            print("✅ Gửi thành công")
        else:
            print("❌ Lỗi:", res.status_code)
    except Exception as e:
        print("❌ Lỗi gửi:", e)

# ---------------- BOT LOOP ----------------
def bot_task():
    while True:
        try:
            send_discord()
            time.sleep(300)  # 5 phút
        except Exception as e:
            print("⚠️ Bot lỗi:", e)
            time.sleep(10)

# ---------------- RUN ----------------
if __name__ == "__main__":
    threading.Thread(target=keep_alive).start()
    threading.Thread(target=bot_task).start()
