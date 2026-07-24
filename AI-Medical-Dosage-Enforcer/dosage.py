import streamlit as st
import pandas as pd

st.set_page_config(page_title="Medical Dosage Assistant")

st.title("💊 AI Medical Dosage Assistant")
st.write("Educational Purpose Only")

# Load medicine data
data = pd.read_csv("medicines.csv")

# Patient Details
age = st.number_input("Age", min_value=0, max_value=100)
weight = st.number_input("Weight (kg)", min_value=1.0)
medicine = st.selectbox("Select Medicine", data["Medicine"])

if st.button("Calculate Dosage"):

    med = data[data["Medicine"] == medicine].iloc[0]

    dose_per_kg = med["DosePerKg"]
    max_daily = med["MaxDailyDose"]

    recommended_dose = weight * dose_per_kg

    st.success(f"Recommended Dose: {recommended_dose:.1f} mg")

    st.info(f"Maximum Daily Dose: {max_daily} mg")

    st.warning(
        "⚠️ This application is for educational purposes only. "
        "Always consult a qualified healthcare professional."
    )