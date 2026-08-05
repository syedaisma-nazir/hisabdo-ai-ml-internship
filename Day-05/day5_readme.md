# Day 5 – Machine Learning Model Comparison

## Overview

For Day 5 of the HisabDo AI/ML Internship Bootcamp, I compared two Machine Learning classification algorithms for predicting whether a student is likely to Pass or Fail.

The two models used were:

1. Logistic Regression
2. Decision Tree

The project builds on the Student Performance Prediction project from Day 4.

---

## Objective

The objective was to train and compare two classification models and evaluate their performance using multiple evaluation metrics rather than relying only on accuracy.

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- Confusion Matrix

---

## Dataset

The project uses the student performance dataset from Day 4.

The dataset contains 35 student records with information including:

- Student Name
- Age
- Gender
- Course
- Attendance
- Assignment Score
- Midterm Score
- Final Score

---

## Data Preprocessing

The dataset was loaded using Pandas and checked for missing values.

A Pass/Fail target was created using the Final Score:

- Final Score >= 70 → Pass (1)
- Final Score < 70 → Fail (0)

The input features used by the models were:

- Attendance
- Assignment Score
- Midterm Score

Final Score was not included as an input feature because it was used to create the target variable.

This prevents target leakage.

---

## Train/Test Split

The dataset was divided into:

- 80% training data
- 20% testing data

Stratified splitting was used to maintain the distribution of Pass and Fail classes in both sets.

---

# Models Used

## 1. Logistic Regression

Logistic Regression was used as the first classification model.

It is suitable for binary classification problems such as predicting:

```text
Pass = 1
Fail = 0