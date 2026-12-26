
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("car_prediction_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# Application title
st.title("Car Price Prediction")
st.write("Predict the selling price of your car using Machine Learning.")

st.divider()

# Input section
st.subheader("Enter Car Details")

year = st.number_input(
    "Manufacturing Year",
    min_value=2000,
    max_value=2026,
    value=2018
)

present_price = st.number_input(
    "Present Price (Lakhs)",
    min_value=0.1,
    value=5.0
)

driven_kms = st.number_input(
    "Kilometres Driven",
    min_value=0,
    value=30000
)

fuel_type = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "CNG"]
)

selling_type = st.selectbox(
    "Selling Type",
    ["Dealer", "Individual"]
)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"]
)

owner = st.selectbox(
    "Number of Previous Owners",
    [0, 1, 2, 3]
)

# Encoding categorical variables
fuel_mapping = {
    "Petrol": 2,
    "Diesel": 1,
    "CNG": 0
}

selling_mapping = {
    "Dealer": 0,
    "Individual": 1
}

transmission_mapping = {
    "Manual": 1,
    "Automatic": 0
}

st.divider()

# Prediction
if st.button("Predict Selling Price", use_container_width=True):

    input_data = pd.DataFrame([{
        "Year": year,
        "Present_Price": present_price,
        "Driven_kms": driven_kms,
        "Fuel_Type": fuel_mapping[fuel_type],
        "Selling_type": selling_mapping[selling_type],
        "Transmission": transmission_mapping[transmission],
        "Owner": owner
    }])

    prediction = model.predict(input_data)

    st.success("Prediction completed!")

    st.subheader("Estimated Selling Price")

    st.metric(
        label="Predicted Price",
        value=f"₹ {prediction[0]:.2f} Lakhs"
    )
