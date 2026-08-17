# Day 12 - Structured Request and Response Models
# HisabDo AI/ML Internship

from pydantic import BaseModel, Field


class ExpenseRequest(BaseModel):
    """
    Structured input received from the application.
    """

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


class ExpenseResponse(BaseModel):
    """
    Structured response returned to the application.
    """

    description: str
    amount: float
    payment_method: str
    category: str
    confidence: float = Field(
        ge=0,
        le=1
    )