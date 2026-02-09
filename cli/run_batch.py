# cli/run_batch.py

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import argparse
import numpy as np
from models.isolation_forest import IsolationForest
from models.lof import LOF
from models.autoencoder import AutoEncoderModel
from ensemble.scorer import EnsembleScorer
from utils.config import ANOMALY_PERCENTILE

def main():
    parser = argparse.ArgumentParser(description="Batch Anomaly Detection")
    parser.add_argument("--rows", type=int, default=100)
    args = parser.parse_args()

    # Simulated feature matrix
    X = np.random.normal(0, 1, (args.rows, 4))
    X[-5:] += 6  # inject anomalies

    # Models
    iso = IsolationForest()
    iso.fit(X)

    lof = LOF()
    lof.fit(X)

    ae = AutoEncoderModel(input_dim=4)
    ae.fit(X)

    # Scores
    if_scores = iso.anomaly_score(X)
    lof_scores = lof.anomaly_score()
    ae_scores = ae.anomaly_score(X)

    # Ensemble
    scorer = EnsembleScorer()
    final_scores = scorer.score(if_scores, lof_scores, ae_scores)

    threshold = np.percentile(final_scores, ANOMALY_PERCENTILE)

    print(f"Threshold: {threshold:.3f}")
    print("Anomalies:")
    for i, score in enumerate(final_scores):
        if score > threshold:
            print(f"Row {i} flagged (score={score:.3f})")

if __name__ == "__main__":
    main()
