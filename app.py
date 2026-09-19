import streamlit as st
import pandas as pd
import joblib


# Load trained model
model = joblib.load("models/water_potability_model.pkl")


# Page configuration
st.set_page_config(
    page_title="Water Quality Prediction",
    page_icon="💧",
    layout="centered"
)


# Title
st.title("💧 Water Quality Prediction System")

st.write(
    "Enter the water quality parameters below "
    "to predict whether the water is potable or not."
)


# Input parameters

ph = st.number_input(
    "pH",
    min_value=0.0,
    max_value=14.0,
    value=7.0
)

hardness = st.number_input(
    "Hardness",
    min_value=0.0,
    value=200.0
)

solids = st.number_input(
    "Solids",
    min_value=0.0,
    value=20000.0
)

chloramines = st.number_input(
    "Chloramines",
    min_value=0.0,
    value=7.0
)

sulfate = st.number_input(
    "Sulfate",
    min_value=0.0,
    value=350.0
)

conductivity = st.number_input(
    "Conductivity",
    min_value=0.0,
    value=400.0
)

organic_carbon = st.number_input(
    "Organic Carbon",
    min_value=0.0,
    value=15.0
)

trihalomethanes = st.number_input(
    "Trihalomethanes",
    min_value=0.0,
    value=60.0
)

turbidity = st.number_input(
    "Turbidity",
    min_value=0.0,
    value=4.0
)


# Prediction button

if st.button("🔍 Predict Water Quality"):

    input_data = pd.DataFrame({
        "ph": [ph],
        "Hardness": [hardness],
        "Solids": [solids],
        "Chloramines": [chloramines],
        "Sulfate": [sulfate],
        "Conductivity": [conductivity],
        "Organic_carbon": [organic_carbon],
        "Trihalomethanes": [trihalomethanes],
        "Turbidity": [turbidity]
    })

    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("💧 Water is predicted to be POTABLE")
    else:
        st.error("⚠️ Water is predicted to be NOT POTABLE")