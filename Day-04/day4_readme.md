# Day 4 – Student Performance Prediction

## Overview

For Day 4 of the HisabDo AI/ML Internship Bootcamp, I built my first Machine Learning classification project.

The goal of this project was to predict whether a student is likely to **Pass or Fail** based on their academic performance and attendance.

## Problem Statement

The project uses student performance data to predict a binary outcome:

- `1` = Pass
- `0` = Fail

The dataset contains 35 student records.

## Dataset Features

The dataset contains the following information:

- Student Name
- Age
- Gender
- Course
- Attendance
- Assignment Score
- Midterm Score
- Final Score

## Data Preprocessing

The dataset was loaded using Pandas.

The data was checked for:

- Missing values
- Data types
- Invalid values

No missing values were found in the dataset.

A target column called `Pass` was created using the final score:

- Final Score >= 70 → Pass (`1`)
- Final Score < 70 → Fail (`0`)

The original 50-point threshold was initially tested, but it classified every student as Pass. Since a classification model requires at least two classes, the threshold was changed to 70 to create both Pass and Fail classes.

## Features Used

The following features were used as inputs for the Machine Learning model:

- Attendance
- Assignment Score
- Midterm Score

Final Score was not used as an input feature because it was used to create the Pass/Fail target. This avoids target leakage.

## Train/Test Split

The dataset was divided into:

- 80% training data
- 20% testing data

A fixed random state was used to make the results reproducible.

## Machine Learning Model

### Logistic Regression

Logistic Regression was selected because this is a binary classification problem.

The model learns patterns from the training data and predicts whether students in the test set are likely to Pass or Fail.

## Model Evaluation

The model was evaluated using:

- Accuracy
- Confusion Matrix
- Classification Report

The classification report includes:

- Precision
- Recall
- F1-score
- Support

### Accuracy

**Replace this line with your actual accuracy:**

`Accuracy: XX.XX%`

### Confusion Matrix

The confusion matrix shows:

- True Positives
- True Negatives
- False Positives
- False Negatives

The confusion matrix visualization is included in this project.

## Visualizations

### 1. Confusion Matrix

The confusion matrix visualizes the correct and incorrect predictions made by the Logistic Regression model.

### 2. Actual vs Predicted Results

This visualization compares the actual Pass/Fail results with the model's predicted results for the test students.

## What I Learned

Through this project, I learned:

- How to prepare data for Machine Learning
- How to create a target variable
- Why a classification dataset needs more than one class
- How to select useful features
- How to split data into training and testing sets
- How Logistic Regression works for binary classification
- How to make predictions using a trained model
- How to evaluate a classification model
- How to interpret a confusion matrix and classification report
- How to visualize model results

## Tools and Technologies

- Python
- Pandas
- Scikit-learn
- Matplotlib
- Visual Studio Code
- Git
- GitHub

## Project Structure

```text
Day-04/
│
├── student_performance_ml.csv
├── student_performance_prediction.py
├── confusion_matrix.png
├── actual_vs_predicted.png
└── day4_readme.md