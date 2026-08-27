from database.db import connection, cursor

def deactivate_alert(alert):

    query = """
        UPDATE alerts
        SET is_active = 0
        WHERE id = %s
    """

    cursor.execute(query, (alert["id"],))

    connection.commit()


def save_trigger_history(alert, trigger_price):

    query = """
        INSERT INTO triggered_alerts 
        (
            alert_id, 
            symbol,
            condition_type,
            target_price,
            trigger_price

        )
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, 
                   (
                       alert['id'], 
                       alert['symbol'], 
                       alert['condition_type'], 
                       alert['target_price'],
                       trigger_price
                   ))

    connection.commit()