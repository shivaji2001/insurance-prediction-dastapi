from fastapi import FastAPI
import pickle
import pandas as pd
from fastapi.responses import JSONResponse
from schema.userinput import UserInput
from model.predict import model
from model.predict import predict_output
from schema.prediction_response import PredictionResponse
app = FastAPI()


MODEL_VERSION = "1.0.0"


@app.get("/")
def running_status():
    return "Backend is running"


@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "model_version": MODEL_VERSION,
        "model_loaded": model is not None,
    }


@app.post("/predict",response_model=PredictionResponse)
def predict_premium(data: UserInput):
    input_data = {
        "bmi": data.bmi,
        "age_group": data.age_group,
        "lifestyle_risk": data.lifestyle_risk,
        "city_tier": data.city_tier,
        "income_lpa": data.income_lpa,
        "occupation": data.occupation,
    }
    try:
        prediction = predict_output(input_data)
        return JSONResponse(status_code=200, content={"predicted_category": prediction})
    except Exception as e:
        return JSONResponse(status_code=500,content=str(e))
