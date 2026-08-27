from SmartApi import SmartConnect
from dotenv import load_dotenv
import os
import time


from alerts import ALERTS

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
        for alert in ALERTS:
            data = smartApi.ltpData(
                alert["exchange"],
                alert["symbol"],
                alert["token"]
            )

            ltp = data["data"]["ltp"]

            print(f'{alert["symbol"]} : {ltp}')

            if(
                alert["condition"] == ">" and
                ltp > alert["target"] and
                not alert["triggered"]
            ):
                print(
                    f'ALERT: {alert["symbol"]} crossed {alert["target"]}'
                )

                alert["triggered"] = True

        
        print("")
        time.sleep(2)

    except Exception as e:
        print("Error fetching LTP data:", e)
        # break


