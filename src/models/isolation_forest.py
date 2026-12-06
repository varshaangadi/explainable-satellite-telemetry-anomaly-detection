import numpy as np
from sklearn.ensemble import IsolationForest


class IsolationForestDetector:
    def __init__(
        self,
        n_estimators=100,
        max_samples="auto",
        random_state=42,
    ):
        self.model = IsolationForest(
            n_estimators=n_estimators,
            max_samples=max_samples,
            contamination="auto",
            random_state=random_state,
        )

    def fit(self, X):
        self.model.fit(X)
        return self

    def score(self, X):
        scores = self.model.score_samples(X)

        # sklearn gives larger score_samples values
        # to more normal observations.
        # Our project convention is the opposite:
        # larger score = stronger anomaly evidence.
        anomaly_scores = -scores

        return anomaly_scores
