from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib
from tensorflow.keras.models import load_model

# charger les artefacts
model = load_model("diabetes_model.h5")
scaler = joblib.load("scaler.pkl")
le_gender = joblib.load("encoder_gender.pkl")
le_smoking = joblib.load("encoder_smoking.pkl")

app = FastAPI(title="API Prediction Diabete")


# structure des données envoyées
class Patient(BaseModel):

    gender: str
    age: float
    hypertension: int
    heart_disease: int
    smoking_history: str
    bmi: float
    HbA1c_level: float
    blood_glucose_level: float


@app.get("/")
def home():
    return {"message": "API Prediction Diabete active"}


@app.post("/predict")
def predict_diabetes(data: Patient):

    # encoder les variables
    gender = le_gender.transform([data.gender])[0]
    smoking = le_smoking.transform([data.smoking_history])[0]

    # créer le vecteur
    X = np.array([[

        gender,
        data.age,
        data.hypertension,
        data.heart_disease,
        smoking,
        data.bmi,
        data.HbA1c_level,
        data.blood_glucose_level

    ]])

    # normalisation
    X_scaled = scaler.transform(X)

    # prédiction
    prediction = model.predict(X_scaled)[0][0]

    return {
        "probability_diabetes": float(prediction),
        "prediction": "Diabetic" if prediction > 0.5 else "Not Diabetic"
    }