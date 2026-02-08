from main import run_booking
import datetime

test_data = {
    "from_station": "Kota",
    "to_station": "NDLS",
    "journey_date": datetime.date(2026, 3, 5),
    "class_type": "AC 2 Tier (2A)",
    "passenger_name": "Test User",
    "age": 25,
    "gender": "M",
    "irctc_user": "your_id",
    "irctc_pass": "your_pass",
    "train_number": "12951",
    "mobile_number": "9999999999",
    "berth": "LB"
}

run_booking(test_data)
