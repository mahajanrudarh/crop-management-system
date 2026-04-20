
import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("crop_model.pkl", "rb"))

st.set_page_config(page_title="CropMate AI", page_icon="🌱", layout="centered")


st.markdown(
    """
    <style>
    .stApp {
        background: url("farmer.jpeg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #e6ffe6;
    }
    h1, h4, label, .stNumberInput, .stButton button {
        color: #90ee90 !important;
    }
    .stButton button {
        background-color: #228B22 !important;
        color: white !important;
        border-radius: 12px;
        padding: 10px 20px;
        font-weight: bold;
    }
    .stButton button:hover {
        background-color: #006400 !important;
        color: #e6ffe6 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.markdown(
    "<h1 style='text-align: center; color: #90ee90;'>🌱 CropMate AI</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<h4 style='text-align: center; color: #90ee90;'>Smart Crop Recommendation System powered by AI</h4>",
    unsafe_allow_html=True
)

# Input fields
N = st.number_input("🟢 Nitrogen (N)", 0, 200, 50)
P = st.number_input("🟢 Phosphorus (P)", 0, 200, 40)
K = st.number_input("🟢 Potassium (K)", 0, 200, 40)
temperature = st.number_input("🟢 Temperature (°C)", 0.0, 50.0, 25.0)
humidity = st.number_input("🟢 Humidity (%)", 0.0, 100.0, 70.0)
ph = st.number_input("🟢 Soil pH", 0.0, 14.0, 6.5)
rainfall = st.number_input("🟢 Rainfall (mm)", 0.0, 500.0, 100.0)

# Prediction
if st.button("🌾 Recommend Crop"):
    try:
        features = np.array([[N, P, K, temperature, humidity, ph, rainfall]])
        prediction = model.predict(features)
        st.success(f"✅ Recommended Crop: **{prediction[0]}**")
    except Exception as e:
        st.error(f"⚠️ Error in prediction: {e}")

