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

print("Login Successful", end="\n\n")
is_inside = False


while True:
    


    try:
        exchange_tokens = {
            "NSE" : []
        }

        for alert in ALERTS:

            if alert["token"] not in exchange_tokens["NSE"]:
                exchange_tokens["NSE"].append(
                    alert["token"]
                )

        # print("exchange_tokens : ", exchange_tokens)
        
        market_data = smartApi.getMarketData(
            "LTP",
            exchange_tokens
        )

        fetched_data = market_data["data"]["fetched"]

        # print("fetched_data : ", fetched_data)

        price_map = {}

        for item in fetched_data:
            token = item["symbolToken"]
            price_map[token] = item["ltp"]
            print(f'{item["tradingSymbol"]} : {item["ltp"]}')
        
        print("")
        # print("price_map", price_map)
        # print("ALERTS : ", [alert['triggered'] for alert in ALERTS])

        for alert in ALERTS:
            token = alert["token"]
            ltp = price_map.get(token)
            # print(token, ltp)
            
            if ltp is None:
                continue

            # print(alert["condition"], ltp, alert["target"], alert["triggered"])
            if(
                alert["condition"] == '>' 
                and ltp > float(alert["target"] )
                and not alert["triggered"]  
            ):
                print(f'ALERT : {alert["symbol"]} crossed {alert["target"]}')
                alert["triggered"] = True
        time.sleep(0.5)
    except Exception as e:
        print(e)    