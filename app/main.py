from fastapi import FastAPI
import joblib
import numpy as np
from app.schema import CustomerInput

app = FastAPI()

model = joblib.load("model/model.joblib")

@app.get("/")
def home():
    return {"message": "ML Churn Prediction API"}

@app.post("/predict-risk")
def predict(data: CustomerInput):

    features = np.array([
        data.tenure,
        data.MonthlyCharges,
        data.TotalCharges
    ]).reshape(1, -1)

    prediction = model.predict(features)

    return {"churn": int(prediction[0])}