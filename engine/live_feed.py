from SmartApi.smartWebSocketV2 import SmartWebSocketV2
from SmartApi import SmartConnect
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("ANGEL_API_KEY")
CLIENT_CODE = os.getenv("ANGEL_CLIENT_CODE")    
PASSWORD = os.getenv("ANGEL_PASSWORD")

smartApi = SmartConnect(api_key=API_KEY)

otp = input("Enter TOTP:")

session = smartApi.generateSession(
    CLIENT_CODE,
    PASSWORD,
    otp
)

AUTH_TOKEN = session['data']['jwtToken']
FEED_TOKEN = smartApi.getfeedToken()

print("Login Successful")

sws = SmartWebSocketV2(
    AUTH_TOKEN,
    API_KEY,
    CLIENT_CODE,
    FEED_TOKEN,
    max_retry_attempt=0
)

TOKEN_LIST = [
    {
        "exchangeType" : 1,
        "tokens": ["26009"]
    }
]

def on_data(wsapp):
    print("Live Tick:", message)

def on_open(wsapp):
    print("WebSocket opened")

    sws.subscribe(
        coorelation_id="abc123",
        mode=1,
        token_list=TOKEN_LIST
    )


def on_error(wsapp, error):
    print("Error:",error)

def on_close(wsapp):
    print("WebSocket closed")


sws.on_open = on_open
sws.on_data = on_data
sws.on_error = on_error
sws.on_close = on_close

sws.connect()
