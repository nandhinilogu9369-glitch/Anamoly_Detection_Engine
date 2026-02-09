# explainability/feature_contributions.py

import numpy as np

class FeatureContributionExplainer:
    def __init__(self):
        self.baseline = None

    def fit_baseline(self, X):
        """
        X: historical normal feature matrix
        """
        self.baseline = {
            "mean": np.mean(X, axis=0),
            "std": np.std(X, axis=0) + 1e-6
        }

    def explain(self, x, feature_names):
        """
        x: single feature vector
        """
        z_scores = (x - self.baseline["mean"]) / self.baseline["std"]

        contributions = {
            feature_names[i]: round(z_scores[i], 2)
            for i in range(len(feature_names))
        }

        return contributions
