import streamlit as st
import requests
from utils.predictor import predict_disease
from utils.diet_recommender import get_diet

st.set_page_config(page_title="AI Health Bot", layout="centered")
st.title("AI-Powered Health Assistant")

st.markdown("Enter your symptoms to get a disease prediction, dietary advice, and hospital suggestions.")

# --- Input Fields ---
name = st.text_input("Enter your name")
age = st.number_input(" Enter your age", min_value=1, max_value=120, step=1)
user_input = st.text_input(" Enter your symptoms (comma or space separated):")

# --- Diagnose Button ---
if st.button("🔍 Diagnose"):
    if user_input:
        disease = predict_disease(user_input)
        diet = get_diet(disease)

        # Simple precautions for demo
        precautions = f"Take proper rest and follow the diet for {disease}."

        # Save in session
        st.session_state.update({
            'name': name or "Patient",
            'age': age,
            'symptoms': user_input,
            'diagnosis': disease,
            'diet': diet,
            'precautions': precautions
        })
    else:
        st.warning("Please enter your symptoms.")

# --- Display Results ---
if 'diagnosis' in st.session_state:
    st.success(f"Predicted Disease: **{st.session_state['diagnosis']}**")
    st.info(f"Suggested Diet: {st.session_state['diet']}")

    # --- Hospital Search ---
    location = st.text_input("📍 Your City/Area for Hospital Search", "Delhi")

    if st.button("Show Nearby Hospitals"):
        query = f"hospitals near {location}"
        maps_url = f"https://www.google.com/maps/search/{query.replace(' ', '+')}"
        st.markdown(f"[🗺️ View hospitals near {location}]({maps_url})", unsafe_allow_html=True)

    # --- PDF Report Generation (via FastAPI) ---
    if st.button("Generate Medical Report PDF"):
        api_url = "http://localhost:8000/generate-report"  # Change if running remotely

        payload = {
            "name": st.session_state['name'],
            "age": st.session_state['age'],
            "symptoms": st.session_state['symptoms'],
            "diagnosis": st.session_state['diagnosis'],
            "diet": st.session_state['diet'],
            "precautions": st.session_state['precautions']
        }

        response = requests.post(api_url, json=payload)

        if response.status_code == 200:
            result = response.json()
            report_url = result.get("report_path")
            full_url = f"http://localhost:8000{report_url}"  # Add full URL
            st.success("PDF report generated successfully.")
            st.markdown(f"[⬇Click here to download PDF report]({full_url})", unsafe_allow_html=True)
        else:
            st.error("Failed to generate report. Please check the server.")
