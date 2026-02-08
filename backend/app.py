import streamlit as st
from datetime import datetime
from db import insert_booking

st.title("Train Booking Scheduler")

from_station = st.text_input("From Station")
to_station = st.text_input("To Station")
journey_date = st.date_input("Journey Date")
class_type = st.selectbox("Class", ["Anubhuti Class (EA)",
"AC First Class (1A)",
"Vistadome AC (EV)",
"Exec. Chair Car (EC)",
"AC 2 Tier (2A)",
"First Class (FC)",
"AC 3 Tier (3A)",
"AC 3 Economy (3E)",
"Vistadome Chair Car (VC)",
"AC Chair car (CC)"
"Sleeper (SL)",
"Vistadome Non AC (VS)"
"Second Sitting (2S)"])

name = st.text_input("Passenger Name")
age = st.number_input("Age", 1, 100)
gender = st.selectbox("Gender", ["Male","Female"])

irctc_user = st.text_input("IRCTC User ID")
irctc_pass = st.text_input("IRCTC Password", type="password")

schedule_time = st.datetime_input("Schedule Time")

if st.button("Save Booking"):
    data = (
        from_station,
        to_station,
        journey_date,
        class_type,
        name,
        age,
        gender,
        irctc_user,
        irctc_pass,
        schedule_time
    )

    insert_booking(data)
    st.success("Booking scheduled successfully!")
