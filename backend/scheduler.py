import time
from datetime import datetime
from db import get_pending_bookings, update_status
from main import run_booking  # your selenium function

while True:
    now = datetime.now()

    bookings = get_pending_bookings(now)

    for booking in bookings:
        booking_id = booking["id"]

        print("Starting booking:", booking_id)
        update_status(booking_id, "running")

        try:
            run_booking(booking)   # send full row to selenium
            update_status(booking_id, "completed")

        except Exception as e:
            print(e)
            update_status(booking_id, "failed")

    time.sleep(5)
