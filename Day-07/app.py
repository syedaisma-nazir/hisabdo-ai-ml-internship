from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np

# Load trained model
model = joblib.load("Day-07/student_model.pkl")

# Create FastAPI app
app = FastAPI(
    title="Student Performance Prediction API",
    description="Predict whether a student will Pass or Fail.",
    version="1.0"
)

# Input schema
class StudentData(BaseModel):
    attendance: float
    assignment_score: float
    midterm_score: float
    final_score: float

@app.get("/")
def home():
    return {
        "message": "Student Performance Prediction API is running."
    }

@app.post("/predict")
def predict(data: StudentData):

    # Basic validation
    if not (0 <= data.attendance <= 100):
        raise HTTPException(status_code=400, detail="Attendance must be between 0 and 100.")

    for score in [
        data.assignment_score,
        data.midterm_score,
        data.final_score
    ]:
        if not (0 <= score <= 100):
            raise HTTPException(status_code=400, detail="Scores must be between 0 and 100.")

    # The model was trained using these three features
    features = np.array([
        [
            data.attendance,
            data.assignment_score,
            data.midterm_score
        ]
    ])

    prediction = model.predict(features)[0]

    # Probability (if supported)
    probability = None
    if hasattr(model, "predict_proba"):
        probability = float(model.predict_proba(features)[0][prediction])

    return {
        "prediction": "Pass" if prediction == 1 else "Fail",
        "confidence": round(probability, 4) if probability is not None else None
    }