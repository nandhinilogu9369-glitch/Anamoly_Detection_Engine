import numpy as np
from models.isolation_forest import IsolationForest
from models.lof import LOF
from models.autoencoder import AutoEncoderModel

# Fake feature data
X = np.random.normal(0, 1, (100, 4))
X[95:] += 6  # Inject anomalies

# Isolation Forest
iso = IsolationForest()
iso.fit(X)
print("Isolation scores:", iso.anomaly_score(X)[95:])

# LOF
lof = LOF()
lof.fit(X)
print("LOF scores:", lof.anomaly_score()[95:])

# Autoencoder
ae = AutoEncoderModel(input_dim=4)
ae.fit(X)
print("AE scores:", ae.anomaly_score(X)[95:])


print("Normal AE mean:", ae.anomaly_score(X[:90]).mean())
print("Anomaly AE mean:", ae.anomaly_score(X[95:]).mean())
