import numpy as np
from models.isolation_forest import IsolationForest
from models.lof import LOF
from models.autoencoder import AutoEncoderModel
from ensemble.scorer import EnsembleScorer

# Generate synthetic feature data
X = np.random.normal(0, 1, (100, 4))
X[95:] += 6  # Inject anomalies

# Train models
iso = IsolationForest()
iso.fit(X)

lof = LOF()
lof.fit(X)

ae = AutoEncoderModel(input_dim=4)
ae.fit(X)

# Get scores
if_scores = iso.anomaly_score(X)
lof_scores = lof.anomaly_score()
ae_scores = ae.anomaly_score(X)

# Ensemble
ensemble = EnsembleScorer()
final_scores = ensemble.score(if_scores, lof_scores, ae_scores)

# Threshold
threshold = np.percentile(final_scores, 90)


print("Threshold:", threshold)
print("Final scores (last 5):", final_scores[95:])
print("Anomaly flags:", final_scores > threshold)
