from fastapi import FastAPI
from typing import List

app = FastAPI(title="Anomaly Detection API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(features: List[float]):
    return {
        "received": features,
        "final_score": 0.9,
        "is_anomaly": True
    }
