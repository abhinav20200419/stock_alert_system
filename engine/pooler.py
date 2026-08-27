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

while True:
    try:
        data = smartApi.ltpData(
            "NSE",
            "RELAINCE-EQ",
            "2885"
        )

        print("LTP Data:", data)
        time.sleep(1)

    except Exception as e:
        print("Error fetching LTP data:", e)
        # break