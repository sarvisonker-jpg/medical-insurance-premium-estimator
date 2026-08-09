import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("medical_insurance_model.pkl")

st.title("Medical Insurance Premium Estimator")

st.write("Enter the details below to estimate medical insurance charges.")

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=30
)

sex = st.selectbox(
    "Sex",
    ["male", "female"]
)

bmi = st.number_input(
    "BMI",
    min_value=10.0,
    max_value=60.0,
    value=25.5
)

children = st.number_input(
    "Number of Children",
    min_value=0,
    max_value=10,
    value=1
)

smoker = st.selectbox(
    "Smoking Status",
    ["no", "yes"]
)

region = st.selectbox(
    "Region",
    ["southwest", "southeast", "northwest", "northeast"]
)

if st.button("Predict Insurance Charges"):

    input_data = pd.DataFrame({
        "age": [age],
        "sex": [sex],
        "bmi": [bmi],
        "children": [children],
        "smoker": [smoker],
        "region": [region]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Insurance Charges: ${prediction[0]:,.2f}"
    )
