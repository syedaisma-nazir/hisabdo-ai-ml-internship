from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from Day_12.ai_service import ExpenseCategorizationService


app = FastAPI(
    title="HisabDo Smart Expense AI Service",
    description="AI integration service for automatic expense categorization",
    version="4.0.0"
)


service = ExpenseCategorizationService(
    "Day-09/expense_data.csv"
)


class ExpenseRequest(BaseModel):

    description: str = Field(
        ...,
        min_length=3,
        max_length=200
    )

    amount: float = Field(
        ...,
        gt=0
    )

    payment_method: str = Field(
        ...,
        min_length=2,
        max_length=30
    )


class ExpenseResponse(BaseModel):

    description: str
    amount: float
    payment_method: str
    category: str
    confidence: float


@app.get("/")
def home():

    return {
        "service": "HisabDo Smart Expense AI Service",
        "version": "4.0.0",
        "endpoint": "/ai/predict"
    }


@app.post(
    "/ai/predict",
    response_model=ExpenseResponse
)
def predict_expense(expense: ExpenseRequest):

    try:

        result = service.predict_category(
            expense.description
        )

        return {
            "description": expense.description.strip(),
            "amount": expense.amount,
            "payment_method": expense.payment_method.strip(),
            "category": result["category"],
            "confidence": result["confidence"]
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to process AI prediction."
        )