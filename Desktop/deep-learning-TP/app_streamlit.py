import streamlit as st
import requests

st.title("Prédiction du Diabète avec Deep-learning")

st.write("Entrez les informations du patient")

gender = st.selectbox("Genre", ["Male", "Female"])

age = st.slider("Age", 1, 100)

hypertension = st.selectbox("Hypertension", [0,1])

heart_disease = st.selectbox("Maladie cardiaque", [0,1])

smoking_history = st.selectbox(
    "Historique tabagisme",
    ["never", "former", "current", "not current", "No Info"]
)

bmi = st.number_input("BMI")

hba1c = st.number_input("HbA1c Level")

glucose = st.number_input("Blood Glucose Level")

if st.button("Prédire"):

    data = {

        "gender": gender,
        "age": age,
        "hypertension": hypertension,
        "heart_disease": heart_disease,
        "smoking_history": smoking_history,
        "bmi": bmi,
        "HbA1c_level": hba1c,
        "blood_glucose_level": glucose

    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    result = response.json()

    st.subheader("Résultat")

    st.write("Probabilité :", result["probability_diabetes"])

    st.write("Diagnostic :", result["prediction"])