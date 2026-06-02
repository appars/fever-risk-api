from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import datetime

app = FastAPI(
    title="Fever Risk Predictor API",
    description="Simple Healthcare Deployment Demo for STTP Day-5",
    version="1.2"
)

# Patient Input Model
class PatientVitals(BaseModel):
    age: int = Field(
        default=58,
        example=58,
        description="Patient age in years"
    )

    temperature: float = Field(
        default=102.2,
        example=102.2,
        description="Body temperature in Fahrenheit"
    )

    spo2: int = Field(
        default=91,
        example=91,
        description="Blood oxygen saturation percentage"
    )


# Home Endpoint
@app.get("/")
def home():
    return {
        "message": "Fever Risk Predictor API running",
        "status": "OK"
    }


# Prediction Endpoint
@app.post("/predict")
def predict(vitals: PatientVitals):

    temp = vitals.temperature
    spo2 = vitals.spo2

    # Risk Logic
    if temp > 101 or spo2 < 93:
        risk = "HIGH"
        risk_color = "RED"
        category = "Respiratory / Fever Risk"
        confidence = 0.92
        message = "Immediate medical evaluation advised"

    elif temp > 99 or spo2 < 95:
        risk = "MODERATE"
        risk_color = "ORANGE"
        category = "Observation Needed"
        confidence = 0.75
        message = "Monitor symptoms and consult clinician"

    else:
        risk = "LOW"
        risk_color = "GREEN"
        category = "Low Immediate Risk"
        confidence = 0.88
        message = "Low immediate clinical risk"

    # Response
    return {
        "age": vitals.age,
        "temperature": temp,
        "spo2": spo2,
        "risk": risk,
        "risk_color": risk_color,
        "category": category,
        "confidence": confidence,
        "message": message,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }