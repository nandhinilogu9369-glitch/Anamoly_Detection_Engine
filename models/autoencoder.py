# models/autoencoder.py

import torch
import torch.nn as nn

class AutoEncoder(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 16),
            nn.ReLU(),
            nn.Linear(16, 8)
        )

        self.decoder = nn.Sequential(
            nn.Linear(8, 16),
            nn.ReLU(),
            nn.Linear(16, input_dim)
        )

    def forward(self, x):
        z = self.encoder(x)
        return self.decoder(z)


class AutoEncoderModel:
    def __init__(self, input_dim):
        self.model = AutoEncoder(input_dim)
        self.loss_fn = nn.MSELoss()
        self.optim = torch.optim.Adam(self.model.parameters(), lr=0.001)

    def fit(self, X, epochs=20):
        X = torch.tensor(X, dtype=torch.float32)

        for _ in range(epochs):
            self.optim.zero_grad()
            recon = self.model(X)
            loss = self.loss_fn(recon, X)
            loss.backward()
            self.optim.step()

    def anomaly_score(self, X):
        X = torch.tensor(X, dtype=torch.float32)
        with torch.no_grad():
            recon = self.model(X)
            errors = torch.mean((X - recon) ** 2, dim=1)
        return errors.numpy()
