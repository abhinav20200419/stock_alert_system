from SmartApi import SmartConnect
from dotenv import load_dotenv
import os
import time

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

print("Login Successful")

TARGET_PRICE = 1313
ALERT_SENT = False

while True:
    try:
        
        data = smartApi.ltpData(
            "NSE",
            "RELIANCE-EQ",
            "2885"
        )   
        ltp = data["data"]["ltp"]
        print("Reliance Current LTP:", ltp)

        if ltp >= TARGET_PRICE and not ALERT_SENT:
            print(f"ALERT: RELIANCE has reached the target price of {TARGET_PRICE}!")
            ALERT_SENT = True

        data = smartApi.ltpData(
            "NSE",
            "SBIN-EQ",
            "3045"
        )   
        ltp = data["data"]["ltp"]
        print("SBIN Current LTP:", ltp)
        print("")

        if ltp >= 1028 and not ALERT_SENT:
            print(f"ALERT: SBIN has reached the target price of {TARGET_PRICE}!")
            ALERT_SENT = True

        time.sleep(1)
        
    except Exception as e:
        print("Error fetching LTP data:", e)
        
        