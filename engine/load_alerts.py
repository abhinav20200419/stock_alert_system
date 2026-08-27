from database.db import cursor
import time

def load_active_alerts():
    query = """
        SELECT * FROM alerts WHERE is_active = 1

    """

    cursor.execute(query)

    alerts = cursor.fetchall()
    print("inside load ctive alerts ", time.time())
    return alerts