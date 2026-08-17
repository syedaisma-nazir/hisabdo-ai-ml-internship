# Day 10 - Smart Expense Categorization API
# HisabDo AI/ML Internship

import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# --------------------------------------------------
# 1. Create FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="HisabDo Smart Expense Categorization API",
    description="AI/ML API for automatically categorizing expenses",
    version="1.0.0"
)


# --------------------------------------------------
# 2. Input Data Model
# --------------------------------------------------

class ExpenseRequest(BaseModel):
    description: str


# --------------------------------------------------
# 3. Load Day 9 Dataset
# --------------------------------------------------

data = pd.read_csv("Day-09/expense_data.csv")

data = data.dropna(subset=["description", "category"])

X = data["description"]
y = data["category"]


# --------------------------------------------------
# 4. Create and Train ML Pipeline
# --------------------------------------------------

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english"
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000
        )
    )
])

model.fit(X, y)


# --------------------------------------------------
# 5. Root Endpoint
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "HisabDo Smart Expense Categorization API is running",
        "endpoint": "/predict"
    }


# --------------------------------------------------
# 6. Prediction Endpoint
# --------------------------------------------------

@app.post("/predict")
def predict_expense(expense: ExpenseRequest):

    description = expense.description.strip()

    # Validate input
    if not description:
        raise HTTPException(
            status_code=400,
            detail="Expense description cannot be empty."
        )

    # Make prediction
    prediction = model.predict([description])[0]

    # Get probability/confidence
    probabilities = model.predict_proba([description])[0]

    confidence = float(max(probabilities))

    return {
        "description": description,
        "category": prediction,
        "confidence": round(confidence, 4)
    }