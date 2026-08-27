import os

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler, 
    filters
)

from dotenv import load_dotenv
from telegram_bot.keyboards import (
    main_menu,
    universe_menu,
    stock_menu,
    condition_menu,
    confirm_menu,
    active_alert_actions,
    delete_alert_menu,  
    delete_confirmation_menu,
    history_limit_menu
    
) 
from database.alert_repository import (
    create_alert,
    get_active_alerts,
    deactivate_alert_by_id,
    get_alert_history
)
from data.stock_master import STOCK_GROUPS


load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        "📈 Stock Alert System",
        reply_markup=main_menu()
    )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    print(query.data)

    if query.data == "create_alert":

        await query.edit_message_text(
            "Select Universe",
            reply_markup=universe_menu()
        )
    
    # elif query.data == "nifty50":
    elif query.data.startswith("universe:"):
        group = query.data.split(":")[1]

        # context.user_data["group"] = "nifty50"
        context.user_data["group"] = group
        # await query.edit_message_text(
        #     "Select stock",
        #     reply_markup=stock_menu("nifty50")
        # )
        await query.edit_message_text(
            "Select stock",
            reply_markup=stock_menu(group)
        )
    
    elif query.data.startswith("stock:"):
        
        group = query.data.split(":")[1]
        stock = query.data.split(":")[2]
        context.user_data["stock"] = stock

        await query.edit_message_text(
            f"Selected Stock: {stock}\n\nChoose Condition",
            reply_markup=condition_menu()
        )

    elif query.data.startswith("condition:"):
        condition = query.data.split(":")[1]

        context.user_data["condition"] = condition

        context.user_data["awaiting_price"] = True

        await query.edit_message_text(
            F"""
Selected Stock: {context.user_data['stock']}

Condition: {condition}

Now enter target price : 
            """
        )

    elif query.data == "confirm_alert":
        print(context.user_data)
        stock_name = context.user_data["stock"]
        group = context.user_data["group"]
        stock_data = STOCK_GROUPS[group][stock_name]

        create_alert(
            symbol=stock_data["symbol"],
            token=stock_data["token"],
            exchange_name=stock_data["exchange"],
            condition_type=context.user_data["condition"],
            target_price=context.user_data["target_price"]
        )

        context.user_data.clear()
        await query.edit_message_text(
             "✅ Alert Saved Successfully"
        )

    elif query.data == "cancel_alert":
        context.user_data.clear()
        await query.edit_message_text(
            "❌ Alert Creation Cancelled"
        )

    elif query.data == "active_alerts":
        print("inside active alerts ")
        alerts = get_active_alerts()

        if not alerts:
            await query.edit_message_text(
                "No active alerts found"
            )

        message = "📋 Active Alerts\n\n"

        for index, alert in enumerate(alerts, start=1):

            message += (
                f"{index}. {alert['symbol']} "
                f"{'greater than' if alert['condition_type'] == '>' else 'less than'} "
                f"{alert['target_price']}\n"
            )

        await query.edit_message_text(
            message,
            reply_markup=active_alert_actions()
        )

    elif query.data == "delete_alert_menu":
        alerts = get_active_alerts()

        await query.edit_message_text(
            "Select alert to delete",
            reply_markup=delete_alert_menu(alerts)
        )

    elif query.data.startswith("delete_alert:"):
        alert_id = int(query.data.split(":")[1])
        context.user_data["delete_alert_id"] = alert_id

        await query.edit_message_text(
            "Are you sure you want to delete this alert?",
            reply_markup=delete_confirmation_menu()
        )

    elif query.data == "confirm_delete":
        print("inside confirm delete")
        alert_id = context.user_data["delete_alert_id"]

        deactivate_alert_by_id(alert_id)

        context.user_data.pop("delete_alert_id", None)

        await query.edit_message_text(
            "✅ Alert deleted successfully"
        )

    elif query.data == "cancel_delete":

        context.user_data.pop("delete_alert_id", None)

        await query.edit_message_text("Deletion cancelled")

    elif query.data == "alert_history":

        await query.edit_message_text(
            "How many entries do you want to see?",
            reply_markup=history_limit_menu()
        )
    
    elif query.data.startswith("history_limit:"):
        
        limit = int(query.data.split(":")[1])
        history = get_alert_history(limit)
        if not history:

            await query.edit_message_text(
                "No alert history found"
            )

        message = "📜 Alert History\n\n"

        for index, alert in enumerate(history, start=1):

            message += (
                f"{index}. "
                f"{alert['symbol']} "
                f"{alert['condition_type']} "
                f"{alert['target_price']}\n"
                f"Triggered @ {alert['trigger_price']}\n\n"
            )

        await query.edit_message_text(message)

        

    else:
        await query.edit_message_text(
            f"You clicked: {query.data}"
        )

    # await query.edit_message_text(
    #     f"You clicked: {query.data}"
    # )


async def handle_message(update : Update, context : ContextTypes.DEFAULT_TYPE):
    print("iinside handle_message")
    print(context.user_data)
    if not context.user_data.get("awaiting_price"):
        return 

    # print(" pehli if pass kardi lala")
    price_text = update.message.text.strip()

    try:
        price = float(price_text)

    except ValueError:
        await update.message.reply_text(
            "Please enter a valid number."
        )

        return

    context.user_data["target_price"] = price

    context.user_data["awaiting_price"] = False

    await update.message.reply_text(
        f"""
Confirm Alert

Stock: {context.user_data['stock']}
Condition: {context.user_data['condition']}
Target Price: {price}
        """,
        reply_markup=confirm_menu()
    )


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_click))

app.add_handler(
    MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        handle_message
    )
)

app.run_polling()