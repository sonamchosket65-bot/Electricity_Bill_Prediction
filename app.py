
import streamlit as st
import pandas as pd
import joblib


model = joblib.load('electricity_model.pkl')


st.title("⚡ Electricity Bill Prediction")

st.write("Estimate your monthly electricity bill.")


occupants = st.number_input(
    "Number of Occupants",
    min_value=1,
    max_value=20,
    value=3
)


units = st.number_input(
    "Monthly Units Consumed",
    min_value=0,
    max_value=2000,
    value=160
)

# Input 3
appliances = st.number_input(
    "Number of Electrical Appliances",
    min_value=1,
    max_value=50,
    value=7
)


if st.button("Predict Electricity Bill"):

    input_data = pd.DataFrame({
        'Occupants': [occupants],
        'Units_Consumed': [units],
        'Appliances': [appliances]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Monthly Bill: ₹{prediction[0]:.2f}"
    )
