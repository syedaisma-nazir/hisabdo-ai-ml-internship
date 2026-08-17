# Day 16 – Capstone AI Architecture

## Complete Workflow

User
↓
Website / Web Application / Mobile Application
↓
Backend API
↓
Expense Categorization AI
↓
Categorized Transactions
↓
Financial Insights Service
↓
Spending Analysis
↓
Financial Insight
↓
Application
↓
User

## AI Components

### Expense Categorization

TF-IDF + Logistic Regression

### Financial Insights

Transaction aggregation and statistical analysis.

## Website

The website can send transaction data through the backend API and display the generated financial insight.

## Web Application

The web application can request insights from the backend when the user opens a financial dashboard.

## Mobile Application

The mobile application can request insights through the secure backend API.

The mobile application should not directly expose the ML service.

## Future Improvements

- Monthly spending analysis
- Budget recommendations
- Spending forecasts
- Anomaly detection
- Personalized recommendations
- More advanced ML models