# Day 11 – Smart Expense Categorization

## Overview

Day 11 improves the Smart Expense Categorization feature developed during Day 9 and Day 10.

The system now accepts realistic application-style transaction data including:

- Expense description
- Amount
- Payment method

The API validates the input and returns a predicted expense category with a confidence score.

---

## Input Structure

Example:

```json
{
    "description": "Bought groceries from supermarket",
    "amount": 4500,
    "payment_method": "Debit Card"
}