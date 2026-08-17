from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List


app = FastAPI(
    title="HisabDo Financial Insights API",
    description="Prototype API for AI-powered expense analysis",
    version="1.0.0"
)


class Transaction(BaseModel):
    description: str = Field(..., min_length=3)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=2)


class InsightsRequest(BaseModel):
    transactions: List[Transaction]


class InsightsResponse(BaseModel):
    total_spending: float
    highest_category: str
    highest_category_amount: float
    highest_category_percentage: float
    insight: str


@app.get("/")
def home():
    return {
        "service": "HisabDo Financial Insights API",
        "status": "running",
        "endpoint": "/insights"
    }


@app.post("/insights", response_model=InsightsResponse)
def generate_insights(request: InsightsRequest):

    try:
        transactions = request.transactions

        if not transactions:
            raise HTTPException(
                status_code=400,
                detail="At least one transaction is required."
            )

        total_spending = sum(
            transaction.amount
            for transaction in transactions
        )

        category_totals = {}

        for transaction in transactions:

            category = transaction.category

            category_totals[category] = (
                category_totals.get(category, 0)
                + transaction.amount
            )

        highest_category = max(
            category_totals,
            key=category_totals.get
        )

        highest_amount = category_totals[
            highest_category
        ]

        highest_percentage = (
            highest_amount / total_spending
        ) * 100

        insight = (
            f"Your highest spending category is "
            f"{highest_category}. You spent "
            f"Rs. {highest_amount:,.2f}, which represents "
            f"{highest_percentage:.2f}% of your total spending."
        )

        return {
            "total_spending": round(total_spending, 2),
            "highest_category": highest_category,
            "highest_category_amount": round(
                highest_amount, 2
            ),
            "highest_category_percentage": round(
                highest_percentage, 2
            ),
            "insight": insight
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate financial insights."
        )