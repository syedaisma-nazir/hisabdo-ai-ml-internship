# Day 14 - HisabDo Smart Expense Categorization API

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from Day_12.ai_service import ExpenseCategorizationService


app = FastAPI(
    title="HisabDo Smart Expense Categorization API",
    description="End-to-end AI service for automatic expense categorization",
    version="5.0.0"
)


# Load trained AI service
service = ExpenseCategorizationService(
    "Day-09/expense_data.csv"
)


# -------------------------------
# Input Validation
# -------------------------------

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
        description="Payment method"
    )


# -------------------------------
# Response Validation
# -------------------------------

class ExpenseResponse(BaseModel):

    description: str
    amount: float
    payment_method: str
    category: str
    confidence: float = Field(
        ge=0,
        le=1
    )


# -------------------------------
# Root Endpoint
# -------------------------------

@app.get("/")
def home():

    return {
        "service": "HisabDo Smart Expense Categorization API",
        "status": "running",
        "version": "5.0.0",
        "prediction_endpoint": "/predict"
    }


# -------------------------------
# Prediction Endpoint
# -------------------------------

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