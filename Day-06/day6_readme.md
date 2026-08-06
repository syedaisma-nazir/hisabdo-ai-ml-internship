# Day 6 – Feature Engineering and Hyperparameter Tuning

## Project Overview

In this project, I improved the Student Performance Prediction model by applying feature engineering and hyperparameter tuning techniques.

## Objectives

- Data Cleaning
- Feature Selection
- Feature Scaling
- Train/Test Split
- Logistic Regression Model
- Hyperparameter Tuning using GridSearchCV
- Model Comparison

## Dataset

The dataset contains student information including:

- Attendance
- Assignment Score
- Midterm Score
- Final Score

The target variable was created as:

- Pass = Final Score ≥ 70
- Fail = Final Score < 70

## Feature Engineering

The following preprocessing steps were performed:

- Missing value check
- Feature selection
- Feature scaling using StandardScaler

## Hyperparameter Tuning

GridSearchCV was used to automatically find the best parameters for the Logistic Regression model.

Parameters tested included:

- C
- solver
- max_iter

The best combination was selected using 5-fold cross-validation.

## Evaluation Metrics

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC

## Comparison

The optimized model was compared with the baseline Logistic Regression model.

Results were saved in:

- model_comparison_results.csv

## Visualizations

- accuracy_comparison.png
- metrics_comparison.png

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Matplotlib
- VS Code
- Git
- GitHub

## Conclusion

This project demonstrated how feature scaling and hyperparameter tuning can improve machine learning models. GridSearchCV made it possible to automatically test multiple parameter combinations and select the best-performing model.