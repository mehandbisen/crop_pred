import streamlit as st
import numpy as np
import joblib
import pandas as pd

# Load the model, label encoder, and scaler
model = joblib.load("best_crop_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
scaler = joblib.load("scaler.pkl")  # 👈 Load the saved scaler

st.set_page_config(page_title="🌾 Crop Recommendation System", page_icon="🌱", layout="centered")
st.title("🌾 Crop Recommendation System")

st.markdown("""
Enter the soil and climate details below to get the best crop recommendation 🌾  
""")

col1, col2 = st.columns(2)
with col1:
    N = st.number_input("Nitrogen", 0, 140)
    P = st.number_input("Phosphorus", 5, 145)
    K = st.number_input("Potassium", 5, 205)
with col2:
    temperature = st.number_input("Temperature (°C)", 8.0, 45.0)
    humidity = st.number_input("Humidity (%)", 20.0, 100.0)
    ph = st.number_input("Soil pH", 3.5, 9.5)
    rainfall = st.number_input("Rainfall (mm)", 20.0, 300.0)

if st.button("Predict"):
    # Convert input to DataFrame with same columns as training
    columns = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    features = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]], columns=columns)

    # ✅ Apply the same scaler used during training
    scaled_features = scaler.transform(features)

    # Predict
    prediction = model.predict(scaled_features)[0]

    # Decode the label back to crop name
    crop_name = label_encoder.inverse_transform([prediction])[0]
    
    st.success(f"✅ Recommended Crop: {crop_name}")
