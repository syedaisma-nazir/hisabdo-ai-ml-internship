# Day 12 - AI Service API
# HisabDo AI/ML Internship

from fastapi import FastAPI, HTTPException

from Day_12.models import ExpenseRequest, ExpenseResponse
from Day_12.ai_service import ExpenseCategorizationService


# --------------------------------------------------
# FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="HisabDo AI Expense Categorization Service",
    description="Application-ready AI service for expense categorization",
    version="3.0.0"
)


# --------------------------------------------------
# Load AI Service
# --------------------------------------------------

service = ExpenseCategorizationService(
    "Day-09/expense_data.csv"
)


# --------------------------------------------------
# Root Endpoint
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "HisabDo AI Expense Categorization Service is running",
        "version": "3.0.0",
        "endpoint": "/predict"
    }


# --------------------------------------------------
# Prediction Endpoint
# --------------------------------------------------

@app.post(
    "/predict",
    response_model=ExpenseResponse
)
def predict(expense: ExpenseRequest):

    try:

        result = service.predict_category(
            expense.description
        )

        response = {
            "description": expense.description.strip(),
            "amount": expense.amount,
            "payment_method": expense.payment_method.strip(),
            "category": result["category"],
            "confidence": result["confidence"]
        }

        return response

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="AI service failed to process the request."
        )