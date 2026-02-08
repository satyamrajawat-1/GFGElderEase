from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, date
from db import insert_booking, get_connection

app = FastAPI()


# -----------------------------
# Request Model (matches DB)
# -----------------------------
class Booking(BaseModel):
    from_station: str
    to_station: str
    journey_date: date
    class_type: str
    passenger_name: str
    age: int
    gender: str
    irctc_user: str
    irctc_pass: str
    scheduled_time: datetime
    train_number: str
    mobile_number: str
    berth: str


# -----------------------------
# ADD BOOKING (React will call this)
# -----------------------------
@app.post("/add-booking")
def add_booking(booking: Booking):
    data = (
        booking.from_station,
        booking.to_station,
        booking.journey_date,
        booking.class_type,
        booking.passenger_name,
        booking.age,
        booking.gender,
        booking.irctc_user,
        booking.irctc_pass,
        booking.scheduled_time,
        booking.train_number,
        booking.mobile_number,
        booking.berth
    )

    insert_booking(data)
    return {"message": "Booking added successfully"}


# -----------------------------
# VIEW ALL BOOKINGS (for testing)
# -----------------------------
@app.get("/bookings")
def get_all_bookings():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM bookings ORDER BY id DESC")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return rows
