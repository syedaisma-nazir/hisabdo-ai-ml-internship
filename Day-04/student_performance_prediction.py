# Day 4 - Student Performance Prediction
# HisabDo AI/ML Internship

import pandas as pd

# Load the dataset
data = pd.read_csv("Day-04/student_performance_ml.csv")

print("===== DATASET LOADED =====")
print(data.head())

print("\n===== DATASET INFORMATION =====")
print(data.info())

print("\n===== MISSING VALUES =====")
print(data.isnull().sum())
# Create Pass/Fail target
data["Pass"] = (data["Final Score"] >= 70).astype(int)
print("\n===== CLASS DISTRIBUTION =====")
print(data["Pass"].value_counts().sort_index())

print("\n===== PASS/FAIL TARGET =====")
print(data[["Student Name", "Final Score", "Pass"]])
# Select features and target
features = [
    "Attendance",
    "Assignment Score",
    "Midterm Score"
]

X = data[features]
y = data["Pass"]

print("\n===== FEATURES =====")
print(X.head())

print("\n===== TARGET =====")
print(y.head())

# Split the data into training and testing sets
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n===== TRAIN/TEST SPLIT =====")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
# Train Logistic Regression model
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(random_state=42)

model.fit(X_train, y_train)

print("\n===== MODEL TRAINING =====")
print("Logistic Regression model trained successfully.")
# Make predictions
y_pred = model.predict(X_test)

print("\n===== PREDICTIONS =====")
print(y_pred)
# Model evaluation
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

accuracy = accuracy_score(y_test, y_pred)

print("\n===== MODEL ACCURACY =====")
print(f"Accuracy: {accuracy:.2%}")
conf_matrix = confusion_matrix(y_test, y_pred)

print("\n===== CONFUSION MATRIX =====")
print(conf_matrix)
print("\n===== CLASSIFICATION REPORT =====")
print(classification_report(y_test, y_pred, target_names=["Fail", "Pass"]))
import matplotlib.pyplot as plt
# Visualize confusion matrix
plt.figure(figsize=(6, 5))
plt.imshow(conf_matrix)

plt.title("Confusion Matrix - Student Pass/Fail Prediction")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.xticks([0, 1], ["Fail", "Pass"])
plt.yticks([0, 1], ["Fail", "Pass"])

for i in range(2):
    for j in range(2):
        plt.text(j, i, conf_matrix[i, j],
                 ha="center", va="center")

plt.tight_layout()
plt.savefig("Day-04/confusion_matrix.png")
plt.show()
# Visualize actual vs predicted results
plt.figure(figsize=(7, 5))

plt.plot(range(len(y_test)), y_test.values,
         marker="o", label="Actual")

plt.plot(range(len(y_pred)), y_pred,
         marker="x", label="Predicted")

plt.title("Actual vs Predicted Pass/Fail")
plt.xlabel("Test Student")
plt.ylabel("Result")

plt.yticks([0, 1], ["Fail", "Pass"])
plt.legend()

plt.tight_layout()
plt.savefig("Day-04/actual_vs_predicted.png")
plt.show()