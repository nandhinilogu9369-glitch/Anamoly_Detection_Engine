# cli/run_stream.py

import time
import numpy as np
from models.isolation_forest import IsolationForest
from models.lof import LOF
from models.autoencoder import AutoEncoderModel
from ensemble.scorer import EnsembleScorer

X_hist = np.random.normal(0, 1, (80, 4))

iso = IsolationForest()
iso.fit(X_hist)

lof = LOF()
lof.fit(X_hist)

ae = AutoEncoderModel(input_dim=4)
ae.fit(X_hist)

scorer = EnsembleScorer()

print("Starting streaming detection...")

for i in range(20):
    x = np.random.normal(0, 1, (1, 4))
    if i > 15:
        x += 6  # anomaly

    if_score = iso.anomaly_score(x)
    lof_score = lof.anomaly_score()[-1:]
    ae_score = ae.anomaly_score(x)

    score_buffer = []

for i in range(20):
    x = np.random.normal(0, 1, (1, 4))
    if i > 15:
        x += 6

    if_score = iso.anomaly_score(x)
    lof_score = lof.anomaly_score()[-1:]
    ae_score = ae.anomaly_score(x)

    # buffer scores
    score_buffer.append([
        if_score[0],
        lof_score[0],
        ae_score[0]
    ])

    if len(score_buffer) < 5:
        print(f"Event {i} → warming up")
        continue

    buf = np.array(score_buffer[-20:])

    final = scorer.score(buf[:,0], buf[:,1], buf[:,2])
    print(f"Event {i} → score={final[-1]:.3f}")

    time.sleep(1)
