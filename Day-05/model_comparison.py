# Day 5 - Model Comparison
# HisabDo AI/ML Internship

import pandas as pd

# Load dataset
data = pd.read_csv("Day-05/student_performance_ml.csv")

print("===== DATASET LOADED =====")
print(data.head())

print("\n===== DATASET INFORMATION =====")
print(data.info())

print("\n===== MISSING VALUES =====")
print(data.isnull().sum())
# Create Pass/Fail target
# Final Score >= 70 = Pass (1)
# Final Score < 70 = Fail (0)

data["Pass"] = (data["Final Score"] >= 70).astype(int)

print("\n===== CLASS DISTRIBUTION =====")
print(data["Pass"].value_counts().sort_index())
# Select input features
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
from sklearn.linear_model import LogisticRegression

# Model 1: Logistic Regression
logistic_model = LogisticRegression(random_state=42)

logistic_model.fit(X_train, y_train)

logistic_predictions = logistic_model.predict(X_test)

print("\n===== LOGISTIC REGRESSION =====")
print("Predictions:", logistic_predictions)
from sklearn.tree import DecisionTreeClassifier

# Model 2: Decision Tree
decision_tree_model = DecisionTreeClassifier(
    random_state=42,
    max_depth=3
)

decision_tree_model.fit(X_train, y_train)

decision_tree_predictions = decision_tree_model.predict(X_test)

print("\n===== DECISION TREE =====")
print("Predictions:", decision_tree_predictions)
# ==========================================
# MODEL EVALUATION
# ==========================================

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Calculate metrics for Logistic Regression
logistic_accuracy = accuracy_score(y_test, logistic_predictions)
logistic_precision = precision_score(y_test, logistic_predictions, zero_division=0)
logistic_recall = recall_score(y_test, logistic_predictions, zero_division=0)
logistic_f1 = f1_score(y_test, logistic_predictions, zero_division=0)

# Calculate metrics for Decision Tree
tree_accuracy = accuracy_score(y_test, decision_tree_predictions)
tree_precision = precision_score(y_test, decision_tree_predictions, zero_division=0)
tree_recall = recall_score(y_test, decision_tree_predictions, zero_division=0)
tree_f1 = f1_score(y_test, decision_tree_predictions, zero_division=0)


# ==========================================
# PRINT RESULTS
# ==========================================

print("\n===== LOGISTIC REGRESSION RESULTS =====")
print(f"Accuracy:  {logistic_accuracy:.2%}")
print(f"Precision: {logistic_precision:.2%}")
print(f"Recall:    {logistic_recall:.2%}")
print(f"F1 Score:  {logistic_f1:.2%}")

print("\n===== DECISION TREE RESULTS =====")
print(f"Accuracy:  {tree_accuracy:.2%}")
print(f"Precision: {tree_precision:.2%}")
print(f"Recall:    {tree_recall:.2%}")
print(f"F1 Score:  {tree_f1:.2%}")


# ==========================================
# CONFUSION MATRICES
# ==========================================

logistic_cm = confusion_matrix(y_test, logistic_predictions)
tree_cm = confusion_matrix(y_test, decision_tree_predictions)

print("\n===== LOGISTIC REGRESSION CONFUSION MATRIX =====")
print(logistic_cm)

print("\n===== DECISION TREE CONFUSION MATRIX =====")
print(tree_cm)


# ==========================================
# COMPARISON TABLE
# ==========================================

comparison = pd.DataFrame({
    "Model": [
        "Logistic Regression",
        "Decision Tree"
    ],
    "Accuracy": [
        logistic_accuracy,
        tree_accuracy
    ],
    "Precision": [
        logistic_precision,
        tree_precision
    ],
    "Recall": [
        logistic_recall,
        tree_recall
    ],
    "F1 Score": [
        logistic_f1,
        tree_f1
    ]
})

print("\n===== MODEL COMPARISON =====")
print(comparison.to_string(index=False))

# Save comparison table
comparison.to_csv(
    "Day-05/model_comparison_results.csv",
    index=False
)
# ==========================================
# VISUALIZATIONS
# ==========================================

import matplotlib.pyplot as plt

# Create charts folder
import os
os.makedirs("Day-05/charts", exist_ok=True)


# ------------------------------------------
# 1. Model Accuracy Comparison
# ------------------------------------------

models = ["Logistic Regression", "Decision Tree"]
accuracies = [logistic_accuracy, tree_accuracy]

plt.figure(figsize=(8, 5))
plt.bar(models, accuracies)

plt.title("Model Accuracy Comparison")
plt.xlabel("Model")
plt.ylabel("Accuracy")
plt.ylim(0, 1)

for i, value in enumerate(accuracies):
    plt.text(i, value + 0.02, f"{value:.2%}", ha="center")

plt.tight_layout()
plt.savefig("Day-05/charts/model_accuracy_comparison.png")
plt.show()


# ------------------------------------------
# 2. Precision, Recall and F1 Comparison
# ------------------------------------------

metrics = ["Precision", "Recall", "F1 Score"]

logistic_values = [
    logistic_precision,
    logistic_recall,
    logistic_f1
]

tree_values = [
    tree_precision,
    tree_recall,
    tree_f1
]

x = range(len(metrics))
width = 0.35

plt.figure(figsize=(8, 5))

plt.bar(
    [i - width / 2 for i in x],
    logistic_values,
    width,
    label="Logistic Regression"
)

plt.bar(
    [i + width / 2 for i in x],
    tree_values,
    width,
    label="Decision Tree"
)

plt.xticks(list(x), metrics)
plt.ylabel("Score")
plt.title("Precision, Recall and F1 Score Comparison")
plt.ylim(0, 1)
plt.legend()

plt.tight_layout()
plt.savefig("Day-05/charts/model_metrics_comparison.png")
plt.show()


# ------------------------------------------
# 3. Confusion Matrix Comparison
# ------------------------------------------

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

# Logistic Regression
axes[0].imshow(logistic_cm)
axes[0].set_title("Logistic Regression")
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")
axes[0].set_xticks([0, 1])
axes[0].set_yticks([0, 1])
axes[0].set_xticklabels(["Fail", "Pass"])
axes[0].set_yticklabels(["Fail", "Pass"])

for i in range(2):
    for j in range(2):
        axes[0].text(
            j, i, logistic_cm[i, j],
            ha="center",
            va="center"
        )


# Decision Tree
axes[1].imshow(tree_cm)
axes[1].set_title("Decision Tree")
axes[1].set_xlabel("Predicted")
axes[1].set_ylabel("Actual")
axes[1].set_xticks([0, 1])
axes[1].set_yticks([0, 1])
axes[1].set_xticklabels(["Fail", "Pass"])
axes[1].set_yticklabels(["Fail", "Pass"])

for i in range(2):
    for j in range(2):
        axes[1].text(
            j, i, tree_cm[i, j],
            ha="center",
            va="center"
        )

plt.suptitle("Confusion Matrix Comparison")
plt.tight_layout()

plt.savefig("Day-05/charts/confusion_matrix_comparison.png")
plt.show()
