import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="irctc_bot"
    )

def insert_booking(data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO bookings
    (from_station, to_station, journey_date, class_type,
     passenger_name, age, gender, irctc_user, irctc_pass,
     scheduled_time, train_number, mobile_number, berth)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(query, data)
    conn.commit()

    cursor.close()
    conn.close()


def get_pending_bookings(current_time):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT * FROM bookings
    WHERE status='pending' AND scheduled_time <= %s
    """

    cursor.execute(query, (current_time,))
    rows = cursor.fetchall()

    cursor.close()
    conn.close()
    return rows

def update_status(booking_id, status):
    conn = get_connection()
    cursor = conn.cursor()

    query = "UPDATE bookings SET status=%s WHERE id=%s"
    cursor.execute(query, (status, booking_id))
    conn.commit()

    cursor.close()
    conn.close()
