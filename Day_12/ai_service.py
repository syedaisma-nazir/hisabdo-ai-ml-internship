# Day 12 - AI Service Layer
# HisabDo AI/ML Internship

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class ExpenseCategorizationService:

    def __init__(self, dataset_path):
        """
        Load the dataset and train the ML model.
        """

        self.data = pd.read_csv(dataset_path)

        self.data = self.data.dropna(
            subset=["description", "category"]
        )

        X = self.data["description"]
        y = self.data["category"]

        self.model = Pipeline([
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

        self.model.fit(X, y)

    def predict_category(self, description):
        """
        Predict the category of an expense.
        """

        description = description.strip()

        if not description:
            raise ValueError(
                "Expense description cannot be empty."
            )

        prediction = self.model.predict(
            [description]
        )[0]

        probabilities = self.model.predict_proba(
            [description]
        )[0]

        confidence = float(
            max(probabilities)
        )

        return {
            "category": prediction,
            "confidence": round(confidence, 4)
        }