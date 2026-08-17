# Day 6 - Feature Engineering & Hyperparameter Tuning
# HisabDo AI/ML Internship

import pandas as pd

# Load dataset
data = pd.read_csv("Day-06/student_performance_ml.csv")

print("===== DATASET LOADED =====")
print(data.head())

print("\n===== DATASET INFO =====")
print(data.info())

print("\n===== MISSING VALUES =====")
print(data.isnull().sum())
# Create Pass/Fail target
data["Pass"] = (data["Final Score"] >= 70).astype(int)

print("\n===== CLASS DISTRIBUTION =====")
print(data["Pass"].value_counts().sort_index())
# Select features
features = [
    "Attendance",
    "Assignment Score",
    "Midterm Score"
]

X = data[features]
y = data["Pass"]

print("\n===== FEATURES =====")
print(X.head())
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

print("\n===== FEATURE SCALING COMPLETED =====")
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n===== TRAIN / TEST SPLIT =====")
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
from sklearn.linear_model import LogisticRegression

baseline_model = LogisticRegression(random_state=42)

baseline_model.fit(X_train, y_train)

baseline_predictions = baseline_model.predict(X_test)

print("\n===== BASELINE MODEL TRAINED =====")
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)
# Parameters to test
parameter_grid = {
    "C": [0.01, 0.1, 1, 10, 100],
    "solver": ["liblinear", "lbfgs"],
    "max_iter": [100, 200, 500]
}
grid_search = GridSearchCV(
    estimator=LogisticRegression(random_state=42),
    param_grid=parameter_grid,
    cv=5,
    scoring="accuracy",
    n_jobs=-1
)

grid_search.fit(X_train, y_train)

print("\n===== GRID SEARCH COMPLETED =====")
print("Best Parameters:", grid_search.best_params_)
print("Best Cross Validation Accuracy:", grid_search.best_score_)
best_model = grid_search.best_estimator_

tuned_predictions = best_model.predict(X_test)

print("\n===== OPTIMIZED MODEL TRAINED =====")
# Baseline model metrics
baseline_accuracy = accuracy_score(y_test, baseline_predictions)
baseline_precision = precision_score(y_test, baseline_predictions)
baseline_recall = recall_score(y_test, baseline_predictions)
baseline_f1 = f1_score(y_test, baseline_predictions)
baseline_auc = roc_auc_score(y_test, baseline_predictions)

# Tuned model metrics
tuned_accuracy = accuracy_score(y_test, tuned_predictions)
tuned_precision = precision_score(y_test, tuned_predictions)
tuned_recall = recall_score(y_test, tuned_predictions)
tuned_f1 = f1_score(y_test, tuned_predictions)
tuned_auc = roc_auc_score(y_test, tuned_predictions)

print("\n===== BASELINE MODEL =====")
print(f"Accuracy : {baseline_accuracy:.2%}")
print(f"Precision: {baseline_precision:.2%}")
print(f"Recall   : {baseline_recall:.2%}")
print(f"F1 Score : {baseline_f1:.2%}")
print(f"ROC-AUC  : {baseline_auc:.2%}")

print("\n===== TUNED MODEL =====")
print(f"Accuracy : {tuned_accuracy:.2%}")
print(f"Precision: {tuned_precision:.2%}")
print(f"Recall   : {tuned_recall:.2%}")
print(f"F1 Score : {tuned_f1:.2%}")
print(f"ROC-AUC  : {tuned_auc:.2%}")
comparison = pd.DataFrame({
    "Model": ["Baseline", "Tuned"],
    "Accuracy": [baseline_accuracy, tuned_accuracy],
    "Precision": [baseline_precision, tuned_precision],
    "Recall": [baseline_recall, tuned_recall],
    "F1 Score": [baseline_f1, tuned_f1],
    "ROC-AUC": [baseline_auc, tuned_auc]
})

print("\n===== MODEL COMPARISON =====")
print(comparison)

comparison.to_csv(
    "Day-06/model_comparison_results.csv",
    index=False
)
import matplotlib.pyplot as plt
import os

# Create charts folder
os.makedirs("Day-06/charts", exist_ok=True)

# -----------------------------
# Accuracy Comparison
# -----------------------------
models = ["Baseline", "Tuned"]
accuracy = [baseline_accuracy, tuned_accuracy]

plt.figure(figsize=(6,4))
plt.bar(models, accuracy)
plt.title("Accuracy Comparison")
plt.ylabel("Accuracy")

for i, v in enumerate(accuracy):
    plt.text(i, v + 0.02, f"{v:.2%}", ha="center")

plt.tight_layout()
plt.savefig("Day-06/charts/accuracy_comparison.png")
plt.show()

# -----------------------------
# Metrics Comparison
# -----------------------------
metrics = ["Precision", "Recall", "F1 Score", "ROC-AUC"]

baseline = [
    baseline_precision,
    baseline_recall,
    baseline_f1,
    baseline_auc
]

tuned = [
    tuned_precision,
    tuned_recall,
    tuned_f1,
    tuned_auc
]

x = range(len(metrics))
width = 0.35

plt.figure(figsize=(8,5))

plt.bar([i-width/2 for i in x], baseline, width, label="Baseline")
plt.bar([i+width/2 for i in x], tuned, width, label="Tuned")

plt.xticks(list(x), metrics)
plt.ylim(0,1)
plt.legend()

plt.title("Baseline vs Tuned Model Metrics")

plt.tight_layout()
plt.savefig("Day-06/charts/metrics_comparison.png")
plt.show()
import joblib

# Save the best model
joblib.dump(best_model, "Day-07/student_model.pkl")

print("Model saved successfully!")