

import streamlit as st
from datetime import datetime
from lambda_function import lambda_handler
import json

st.set_page_config(
    page_title="Fog Mode",
    page_icon="🚆",
    layout="centered"
)

st.title("🚆 FOG MODE")
st.subheader("Smart Train Connection Risk Alert System")

st.write(
    "Check the risk of missing your connecting train."
)

st.info(
    "Prototype: Uses passenger-provided journey times and "
    "estimated delays. It does not use live railway data."
)

st.divider()

st.header("Enter Your Journey Details")

train_a = st.time_input(
    "First train arrival time",
    value=datetime.strptime("10:00", "%H:%M").time()
)

train_b = st.time_input(
    "Connecting train departure time",
    value=datetime.strptime("10:45", "%H:%M").time()
)

transfer_time = st.number_input(
    "Platform transfer time (minutes)",
    min_value=0,
    max_value=180,
    value=15
)

delay = st.number_input(
    "Estimated delay of first train (minutes)",
    min_value=0,
    max_value=600,
    value=10
)

if st.button("Check Connection Risk", type="primary"):

    event = {
        "arrival": train_a.strftime("%H:%M"),
        "departure": train_b.strftime("%H:%M"),
        "transfer_time": int(transfer_time),
        "delay": int(delay)
    }

    response = lambda_handler(event, None)

    if response["statusCode"] == 200:
        result = json.loads(response["body"])

        st.divider()
        st.header("Connection Risk Report")

        col1, col2 = st.columns(2)

        col1.metric(
            "Available time",
            f'{result["available_time"]} min'
        )

        col2.metric(
            "Remaining time",
            f'{result["remaining_time"]} min'
        )

        if result["status"] == "SAFE":
            st.success("SAFE - Enough transfer time.")

        elif result["status"] == "RISK":
            st.warning("RISK - Your connection may be difficult.")

        else:
            st.error("MISSED - You may miss your connecting train.")

        st.caption(result["message"])

    else:
        st.error("Unable to calculate. Please check your inputs.")

st.divider()
st.caption("FOG MODE | Smart Train Connection Risk Alert System")
