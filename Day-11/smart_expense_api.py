# Day 11 - Smart Expense Categorization
# HisabDo AI/ML Internship

import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# --------------------------------------------------
# 1. FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="HisabDo Smart Expense Categorization API - Day 11",
    description="Application-style expense categorization API",
    version="2.0.0"
)


# --------------------------------------------------
# 2. Input Data Structure
# --------------------------------------------------

class ExpenseRequest(BaseModel):

    description: str = Field(
        ...,
        min_length=3,
        max_length=200,
        description="Description of the expense"
    )

    amount: float = Field(
        ...,
        gt=0,
        description="Expense amount"
    )

    payment_method: str = Field(
        ...,
        min_length=2,
        max_length=30,
        description="Payment method such as Cash, Card or Bank"
    )


# --------------------------------------------------
# 3. Load Dataset
# --------------------------------------------------

data = pd.read_csv("Day-09/expense_data.csv")

data = data.dropna(
    subset=["description", "category"]
)

X = data["description"]
y = data["category"]


# --------------------------------------------------
# 4. Train ML Pipeline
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
        "version": "2.0.0",
        "endpoint": "/predict"
    }


# --------------------------------------------------
# 6. Prediction Endpoint
# --------------------------------------------------

@app.post("/predict")
def predict_expense(expense: ExpenseRequest):

    description = expense.description.strip()
    payment_method = expense.payment_method.strip()

    # Additional validation
    if not description:
        raise HTTPException(
            status_code=400,
            detail="Expense description cannot be empty."
        )

    if not payment_method:
        raise HTTPException(
            status_code=400,
            detail="Payment method cannot be empty."
        )

    # Prediction
    prediction = model.predict(
        [description]
    )[0]

    # Probability
    probabilities = model.predict_proba(
        [description]
    )[0]

    confidence = float(
        max(probabilities)
    )

    return {
        "description": description,
        "amount": expense.amount,
        "payment_method": payment_method,
        "category": prediction,
        "confidence": round(confidence, 4)
    }