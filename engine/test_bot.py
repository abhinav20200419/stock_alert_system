import requests

TOKEN = "8654360845:AAGCkC8E3pDtm5im5Lgpo-ocHQ7hBOoC_-0"
CHAT_ID = "722385620"

requests.post(
    f"https://api.telegram.org/bot{TOKEN}/sendMessage",
    data={
        "chat_id": CHAT_ID,
        "text": "Hello from stock alert system"
    }
)