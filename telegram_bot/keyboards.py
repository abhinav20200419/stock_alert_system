from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from data.stock_master import STOCK_GROUPS

def main_menu():
    
    keyboard = [
        [InlineKeyboardButton("➕ Create Alert", callback_data="create_alert")],
        [InlineKeyboardButton("📋 Active Alerts", callback_data="active_alerts")],
        [InlineKeyboardButton("📜 Alert History", callback_data="alert_history")]
    ]

    return InlineKeyboardMarkup(keyboard)

def universe_menu():
    
    keyboard = [
        [InlineKeyboardButton("Nifty 50", callback_data="universe:nifty50")],
        [InlineKeyboardButton("Bank Nifty", callback_data="universe:banknifty")],
        [InlineKeyboardButton("Midcap 50", callback_data="universe:midcap50")],
        [InlineKeyboardButton("Smallcap 50", callback_data="universe:smallcap50")],
        # [InlineKeyboardButton("Custom Symbol", callback_data="universe:custom_symbol")]
    ]

    return InlineKeyboardMarkup(keyboard)

def stock_menu(group):
    keyboard = []

    for stock_name in STOCK_GROUPS[group]:
        keyboard.append([
            InlineKeyboardButton(
                stock_name,
                callback_data=f"stock:{group}:{stock_name}"
            )
        ])
    
    return InlineKeyboardMarkup(keyboard)

def condition_menu():

    keyboard = [
        [InlineKeyboardButton("Above >", callback_data="condition:>")],
        [InlineKeyboardButton("Below <", callback_data="condition:<")]
    ]

    return InlineKeyboardMarkup(keyboard)

def confirm_menu():

    keyboard = [
        [
            InlineKeyboardButton(
                "✅ Confirm",
                callback_data="confirm_alert"
            )
        ],
        [
            InlineKeyboardButton(
                "❌ Cancel",
                callback_data="cancel_alert"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


def active_alert_actions():

    keyboard = [
        [
            InlineKeyboardButton(
                "❌ Delete Alert",
                callback_data="delete_alert_menu"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)

def delete_alert_menu(alerts):

    keyboard = []

    for alert in alerts:

        keyboard.append([
            InlineKeyboardButton(
                alert["symbol"],
                callback_data=f"delete_alert:{alert['id']}"
            )
        ])

    return InlineKeyboardMarkup(keyboard)   


def delete_confirmation_menu():

    keyboard = [
        [
            InlineKeyboardButton(
                "✅ Yes",
                callback_data="confirm_delete"
            )
        ],
        [
            InlineKeyboardButton(
                "❌ No",
                callback_data="cancel_delete"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)


def history_limit_menu():

    keyboard = [
        [
            InlineKeyboardButton(
                "Last 5 Alerts",
                callback_data="history_limit:5"
            ),
            InlineKeyboardButton(
                "Last 10 Alerts",
                callback_data="history_limit:10"
            )
        ],
        [
            InlineKeyboardButton(
                "Last 20 Alerts",
                callback_data="history_limit:20"
            ),
            InlineKeyboardButton(
                "Last 50 Alerts",
                callback_data="history_limit:50"
            )
        ]
    ]

    return InlineKeyboardMarkup(keyboard)