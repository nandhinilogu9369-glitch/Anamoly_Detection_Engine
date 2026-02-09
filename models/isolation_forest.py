# models/isolation_forest.py

import random
import numpy as np

class IsolationTree:
    def __init__(self, max_depth):
        self.max_depth = max_depth
        self.left = None
        self.right = None
        self.split_feature = None
        self.split_value = None
        self.size = 0

    def fit(self, X, depth=0):
        self.size = len(X)

        if depth >= self.max_depth or len(X) <= 1:
            return

        self.split_feature = random.randint(0, X.shape[1] - 1)
        min_val = X[:, self.split_feature].min()
        max_val = X[:, self.split_feature].max()

        if min_val == max_val:
            return

        self.split_value = random.uniform(min_val, max_val)

        left_mask = X[:, self.split_feature] < self.split_value
        self.left = IsolationTree(self.max_depth)
        self.right = IsolationTree(self.max_depth)

        self.left.fit(X[left_mask], depth + 1)
        self.right.fit(X[~left_mask], depth + 1)

    def path_length(self, x, depth=0):
        if self.left is None or self.right is None:
            return depth

        if x[self.split_feature] < self.split_value:
            return self.left.path_length(x, depth + 1)
        else:
            return self.right.path_length(x, depth + 1)


class IsolationForest:
    def __init__(self, n_trees=100, max_depth=10):
        self.n_trees = n_trees
        self.max_depth = max_depth
        self.trees = []

    def fit(self, X):
        self.trees = []
        for _ in range(self.n_trees):
            sample = X[np.random.choice(len(X), len(X), replace=True)]
            tree = IsolationTree(self.max_depth)
            tree.fit(sample)
            self.trees.append(tree)

    def anomaly_score(self, X):
        scores = []
        for x in X:
            path_lengths = [tree.path_length(x) for tree in self.trees]
            scores.append(np.mean(path_lengths))
        return np.array(scores)
