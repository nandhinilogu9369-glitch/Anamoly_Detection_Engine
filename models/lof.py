# models/lof.py

import numpy as np

class LOF:
    def __init__(self, k=5):
        self.k = k

    def fit(self, X):
        self.X = X
        self.distances = np.linalg.norm(X[:, None] - X[None, :], axis=2)

    def anomaly_score(self):
        scores = []

        for i in range(len(self.X)):
            neighbors = np.argsort(self.distances[i])[1:self.k + 1]
            reach_dists = np.maximum(
                self.distances[i][neighbors],
                np.mean(self.distances[neighbors][:, neighbors], axis=1)
            )
            lrd = 1 / (np.mean(reach_dists) + 1e-6)

            lrd_ratios = []
            for n in neighbors:
                n_neighbors = np.argsort(self.distances[n])[1:self.k + 1]
                n_reach = np.maximum(
                    self.distances[n][n_neighbors],
                    np.mean(self.distances[n_neighbors][:, n_neighbors], axis=1)
                )
                n_lrd = 1 / (np.mean(n_reach) + 1e-6)
                lrd_ratios.append(n_lrd / lrd)

            scores.append(np.mean(lrd_ratios))

        return np.array(scores)
