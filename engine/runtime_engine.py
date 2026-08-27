from SmartApi import SmartConnect
from dotenv import load_dotenv
import os
import time

from engine.load_alerts import load_active_alerts
from engine.alert_service import(
    deactivate_alert,
    save_trigger_history
)

from notifications.telegram_notifier import send 

load_dotenv()

API_KEY = os.getenv('ANGEL_API_KEY')
CLIENT_CODE = os.getenv("ANGEL_CLIENT_CODE")
PASSWORD = os.getenv("ANGEL_PASSWORD")

smartApi = SmartConnect(api_key=API_KEY)

otp = input("Enter TOTP:")

session = smartApi.generateSession(
    CLIENT_CODE,
    PASSWORD,
    otp
)

print("Login Successful ")

ACTIVE_ALERTS = []

LAST_REFRESH_TIME = 0
REFRESH_INTERVAL = 15  # seconds

while True:

    try:
        current_time = time.time() 

        if (
            current_time - LAST_REFRESH_TIME > REFRESH_INTERVAL
        ) :
            ACTIVE_ALERTS = load_active_alerts()

            print(f'Loaded {len(ACTIVE_ALERTS)} alerts')
            print(f'Loaded alerts are {ACTIVE_ALERTS}')

            LAST_REFRESH_TIME = current_time
        
        if not ACTIVE_ALERTS:
            time.sleep(1)

            continue
        
        # print(ACTIVE_ALERTS)
        exchange_tokens = {
            "NSE": []
        }

        for alert in ACTIVE_ALERTS:
            token = alert["token"]

            if token not in exchange_tokens["NSE"]:
                exchange_tokens["NSE"].append(token)
            
            market_data = smartApi.getMarketData(
                "LTP",
                exchange_tokens
            )
            # print(market_data)

            fetched_data = market_data["data"]["fetched"]

            price_map = {}

            for item in fetched_data:
                token = item["symbolToken"]
                price_map[token] = item["ltp"]

            for alert in ACTIVE_ALERTS:
                token = alert["token"]

                ltp = price_map.get(token)

                if ltp is None:
                    continue

                print(f'{alert['symbol']} : {ltp}')
                # print(type(alert), alert)
                if (
                    alert["condition_type"] == ">"
                    and ltp > float(alert["target_price"])
                ):
                    # print(alert)
                    print(
                        f"ALERT TRIGGERRED: {alert["symbol"]}"
                    )
                    send(
                        f"""
                    🚨 ALERT TRIGGERED

                    Symbol: {alert['symbol']}
                    Condition: {alert['condition_type']}
                    Target: {alert['target_price']}
                    Current: {ltp}
                    """
                    )


                    

                    deactivate_alert(alert)

                    save_trigger_history(
                        alert,
                        ltp
                    )
                    
                    print(f'Loaded {len(ACTIVE_ALERTS)} alerts')
                    ACTIVE_ALERTS.remove(alert)
                    
                    print(f'Loaded {len(ACTIVE_ALERTS)} alerts')


                elif (
                    alert["condition_type"] == "<"
                    and ltp < float(alert["target_price"])
                ):
                    # print(alert)
                    print(
                        f"ALERT TRIGGERRED: {alert['symbol']}"
                    )

                    send(
                        f"""
                    🚨 ALERT TRIGGERED

                    Symbol: {alert['symbol']}
                    Condition: {alert['condition_type']}
                    Target: {alert['target_price']}
                    Current: {ltp}
                    """
                    )

                    deactivate_alert(alert)

                    save_trigger_history(
                        alert,
                        ltp
                    )

                    print(f'Loaded {len(ACTIVE_ALERTS)} alerts')
                    ACTIVE_ALERTS.remove(alert)
                    
                    print(f'Loaded {len(ACTIVE_ALERTS)} alerts')


    except Exception as e:
        print("Error in main loop:", e)
        
    time.sleep(2)