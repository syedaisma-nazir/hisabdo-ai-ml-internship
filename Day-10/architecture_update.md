# Day 10 – Smart Expense Categorization API
## Architecture Update

### 1. Objective

The Day 10 task extends the Smart Expense Categorization POC from Day 9 into a working AI prediction API.

The API accepts an expense description and returns a predicted expense category with a confidence score.

---

## 2. Updated Workflow

```text
User
  ↓
Website / Web Application / Mobile Application
  ↓
FastAPI
  ↓
Input Validation
  ↓
TF-IDF Text Processing
  ↓
Logistic Regression Model
  ↓
Prediction + Confidence
  ↓
JSON Response
  ↓
Application
  ↓
User