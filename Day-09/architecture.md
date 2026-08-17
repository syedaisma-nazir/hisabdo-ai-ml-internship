# Day 9 – Smart Expense Categorization Architecture

## Selected Feature

Smart Expense Categorization

The system automatically predicts the category of an expense from its transaction description.

---

## Basic Architecture

```text
┌──────────────────────┐
│        User          │
│                      │
│ Enters Transaction   │
└──────────┬───────────┘
           │
           │ Expense Description
           ▼
┌──────────────────────┐
│    Application       │
│                      │
│ Website / Web App /  │
│ Mobile Application   │
└──────────┬───────────┘
           │
           │ API Request
           ▼
┌──────────────────────┐
│     AI Service       │
│                      │
│ Prediction Endpoint  │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Text Processing    │
│                      │
│ TF-IDF Vectorizer    │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│     ML Model         │
│                      │
│ Logistic Regression  │
└──────────┬───────────┘
           │
           │ Prediction
           │ + Confidence
           ▼
┌──────────────────────┐
│      Response        │
│                      │
│ Category             │
│ Confidence           │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│    Application       │
│                      │
│ Display Category     │
│ to User              │
└──────────────────────┘