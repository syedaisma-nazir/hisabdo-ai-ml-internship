# Smart Expense Categorization & Financial Insights

## Feature

AI-powered Smart Expense Categorization and Financial Insights.

## Problem

Users may have many financial transactions but may not clearly understand where their money is being spent.

## Proposed Solution

The system automatically categorizes expenses using a machine learning model and analyzes categorized transactions to generate useful spending insights.

## Existing ML Component

The expense categorization system uses:

- TF-IDF
- Logistic Regression
- FastAPI
- Pydantic

## Financial Insights Component

The system calculates:

- Total spending
- Spending by category
- Category percentage
- Highest spending category
- Basic spending insight

## Input

```json
{
    "description": "Bought groceries",
    "amount": 4500,
    "category": "Food & Groceries"
}