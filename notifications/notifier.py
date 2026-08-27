from notifications.telegram_notifier import send

def notify(alert, ltp):

    message = f"""
    🚨 ALERT TRIGGERED

        Symbol: {alert['symbol']}
        Condition: {alert['condition_type']}
        Target: {alert['target_price']}
        Current Price: {ltp}

    """