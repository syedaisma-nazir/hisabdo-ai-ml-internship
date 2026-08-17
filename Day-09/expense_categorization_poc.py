# Day 9 - Smart Expense Categorization POC
# HisabDo AI/ML Internship

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report


# --------------------------------------------------
# 1. Load Dataset
# --------------------------------------------------

data = pd.read_csv("Day-09/expense_data.csv")

print("===== DATASET =====")
print(data)

print("\n===== DATASET INFORMATION =====")
print(data.info())


# --------------------------------------------------
# 2. Check for Missing Values
# --------------------------------------------------

print("\n===== MISSING VALUES =====")
print(data.isnull().sum())


# Remove rows with missing description or category
data = data.dropna(subset=["description", "category"])


# --------------------------------------------------
# 3. Separate Features and Target
# --------------------------------------------------

X = data["description"]
y = data["category"]


# --------------------------------------------------
# 4. Split Dataset
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

print("\n===== TRAIN/TEST SPLIT =====")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))


# --------------------------------------------------
# 5. Create ML Pipeline
# --------------------------------------------------

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english"
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000
        )
    )
])


# --------------------------------------------------
# 6. Train Model
# --------------------------------------------------

model.fit(X_train, y_train)

print("\n===== MODEL TRAINED =====")
print("TF-IDF + Logistic Regression")


# --------------------------------------------------
# 7. Evaluate Model
# --------------------------------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n===== MODEL EVALUATION =====")
print(f"Accuracy: {accuracy:.2f}")

print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(y_test, predictions))


# --------------------------------------------------
# 8. Test New Expenses
# --------------------------------------------------

new_expenses = [
    "Bought fresh vegetables from grocery store",
    "Paid monthly Netflix subscription",
    "Filled petrol in my car",
    "Purchased medicine from pharmacy",
    "Bought a new pair of shoes"
]

predicted_categories = model.predict(new_expenses)

print("\n===== NEW EXPENSE PREDICTIONS =====")

for expense, category in zip(new_expenses, predicted_categories):
    print(f"\nExpense: {expense}")
    print(f"Predicted Category: {category}")


# --------------------------------------------------
# 9. Prediction with Confidence
# --------------------------------------------------

print("\n===== PREDICTIONS WITH CONFIDENCE =====")

probabilities = model.predict_proba(new_expenses)

for expense, category, probability in zip(
    new_expenses,
    predicted_categories,
    probabilities
):

    confidence = max(probability) * 100

    print(f"\nExpense: {expense}")
    print(f"Category: {category}")
    print(f"Confidence: {confidence:.2f}%")