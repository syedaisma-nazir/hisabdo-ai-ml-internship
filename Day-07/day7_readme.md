# Day 7 – Student Performance Prediction API

## Project Overview

This project converts the trained Student Performance Prediction machine learning model into a REST API using FastAPI.

The API accepts student information and predicts whether the student is likely to Pass or Fail.

---

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Uvicorn
- Postman

---

## Project Files

```
Day-07/
│
├── app.py
├── student_model.pkl
├── requirements.txt
├── day7_readme.md
├── screenshots/
│   ├── postman_request.png
│   └── postman_response.png
```

---

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Run the API

```bash
uvicorn Day-07.app:app --reload
```

The API runs at:

```
http://127.0.0.1:8000
```

Interactive documentation:

```
http://127.0.0.1:8000/docs
```

---

## Endpoint

### POST /predict

### Request

```json
{
    "attendance": 90,
    "assignment_score": 85,
    "midterm_score": 80,
    "final_score": 88
}
```

### Response

```json
{
    "prediction": "Pass",
    "confidence": 0.95
}
```

---

## Input Validation

The API validates:

- Attendance (0–100)
- Assignment Score (0–100)
- Midterm Score (0–100)
- Final Score (0–100)

If invalid values are provided, the API returns an appropriate error message.

---

## What I Learned

Through this project, I learned:

- How to deploy a machine learning model as an API.
- How to load a trained model using Joblib.
- How to build REST APIs with FastAPI.
- How to validate user input.
- How to return JSON responses.
- How to test APIs using Postman.