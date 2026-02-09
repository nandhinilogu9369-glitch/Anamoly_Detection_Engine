# ensemble/scorer.py

import numpy as np

class EnsembleScorer:
    def __init__(self, weights=None):
        self.weights = weights or {
            "iforest": 0.3,
            "lof": 0.3,
            "ae": 0.4
        }

    def _min_max(self, scores):
        return (scores - scores.min()) / (scores.max() - scores.min() + 1e-6)

    def score(self, if_scores, lof_scores, ae_scores):
        if_norm = self._min_max(if_scores)
        lof_norm = self._min_max(lof_scores)
        ae_norm = self._min_max(ae_scores)

        final_score = (
            self.weights["iforest"] * if_norm +
            self.weights["lof"] * lof_norm +
            self.weights["ae"] * ae_norm
        )

        return final_score
