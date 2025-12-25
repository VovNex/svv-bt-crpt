import torch
import torch.nn as nn
import torch.optim as optim

class Trainer:
    def __init__(self, model, lr):
        self.model = model
        self.criterion = nn.MSELoss()
        self.optimizer = optim.Adam(self.model.parameters(), lr=lr)

    def train(self, X, y, epochs, batch_size):
        self.model.train()
        dataset_size = X.size(0)

        for epoch in range(epochs):
            total_loss = 0.0

            for i in range(0, dataset_size, batch_size):
                xb = X[i:i+batch_size]
                yb = y[i:i+batch_size]

                self.optimizer.zero_grad()
                preds = self.model(xb)
                loss = self.criterion(preds.squeeze(), yb)
                loss.backward()
                self.optimizer.step()

                total_loss += loss.item()

            avg_loss = total_loss / (dataset_size // batch_size + 1)
            print(f"Epoch {epoch+1}/{epochs} | Loss: {avg_loss:.6f}")
