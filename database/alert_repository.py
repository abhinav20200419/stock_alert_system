from database.db import connection, cursor

def create_alert(
    symbol,
    token,
    exchange_name,
    condition_type,
    target_price
):

    query = """
        INSERT INTO alerts
        (
            symbol,
            token,
            exchange_name,
            condition_type,
            target_price
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s
        )
    """

    cursor.execute(
        query,
        (
            symbol,
            token,
            exchange_name,
            condition_type,
            target_price
        )
    )

    connection.commit()

def get_active_alerts():
    print("inside get active alerts")
    query = """
        SELECT * 
        FROM alerts
        WHERE is_active = 1
        ORDER BY id DESC
    """

    cursor.execute(query)
    

    return cursor.fetchall()


def deactivate_alert_by_id(alert_id):
    print(alert_id)
    query = """
        UPDATE alerts
        SET is_active = 0
        WHERE id = %s
    """

    cursor.execute(query, (alert_id,))

    connection.commit()



def get_alert_history(limit_count=5):



    query = """
        SELECT *
        FROM triggered_alerts
        ORDER BY triggered_at DESC
        LIMIT %s

    """

    cursor.execute(query, (limit_count,))

    return cursor.fetchall()