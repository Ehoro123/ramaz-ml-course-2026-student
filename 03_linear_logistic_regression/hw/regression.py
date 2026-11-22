"""HW03 - Linear and Logistic Regression.

Implement the spec in spec.pdf. The public API of this file is:

    sigmoid(z)
    LinearModel       (shared base class)
    LinearRegression  (subclass of LinearModel)
    LogisticRegression(subclass of LinearModel)

Restrictions: no torch.autograd, no .backward(), no sklearn.linear_model.

Run tests:   uv run pytest
Check score: uv run python score.py
"""

from __future__ import annotations

import torch


def sigmoid(z: torch.Tensor) -> torch.Tensor:
    """See spec.pdf section 2 (standalone sigmoid)."""

    sigma = 1/(1+ torch.exp(-z))

    return sigma
    # raise NotImplementedError("Implement sigmoid()")


class LinearModel:
    """See spec.pdf section 3 (shared LinearModel base class)."""
    def __init__(self, n_features: int, lr: float = 0.1) -> None:
        self.w = torch.zeros(n_features, dtype=torch.float32)
        self.b = torch.tensor(0.0)
        self.lr = lr

    def gradient(self, X: torch.Tensor, y_true: torch.Tensor, y_pred: torch.Tensor)-> tuple[torch.Tensor, torch.Tensor]:
        dw = (1/X.shape[0])*(X.T@(y_pred-y_true))
        db = (y_pred-y_true).mean()

        return dw, db

    def fit(self, X: torch.Tensor, y: torch.Tensor, epochs: int = 200) -> list[float]:
        history = []
        for i in range(epochs):
            y_pred = self.forward(X)
            loss = self.loss(y_pred, y).item()
            dw, db = self.gradient(X, y, y_pred)
            self.w -= self.lr*dw
            self.b -= self.lr*db
            history.append(loss)

        return history

class LinearRegression(LinearModel):
    """See spec.pdf section 4 (LinearRegression: forward + MSE loss)."""
    def forward(self, X: torch.Tensor) -> torch.Tensor:
        y_pred = X@self.w+self.b
        return y_pred

    def loss(self, y_pred: torch.Tensor, y_true: torch.Tensor) -> torch.Tensor:
        mse = 0.5*((y_pred-y_true)**2).mean()
        # .mean combines .sum and dividing by n which makes perfect sense

        return mse

    def predict(self, X: torch.Tensor) -> torch.Tensor:
        
        return self.forward(X)



class LogisticRegression(LinearModel):
    """See spec.pdf section 5 (LogisticRegression: forward, BCE, predict)."""
    def forward(self, X: torch.Tensor) -> torch.Tensor:
        y_pred = sigmoid(X@self.w+self.b)
        return y_pred

    def loss(self, y_pred: torch.Tensor, y_true: torch.Tensor) -> torch.Tensor:
        y_clamped = torch.clamp(y_pred,1e-7,1-1e-7)
        # bce = -(y_true*torch.log(y_pred)+(1-y_true)*torch.log(1-y_pred)).mean()
        bce = -(y_true*torch.log(y_clamped)+(1-y_true)*torch.log(1-y_clamped)).mean()
        return bce

    def predict_proba(self, X: torch.Tensor) -> torch.Tensor:
        return self.forward(X)

    def predict(self, X: torch.Tensor) -> torch.Tensor:
        # if self.predict_proba > 0.5:
        #     return 1
        # else:
        #     return 0
        return (self.predict_proba(X)>0.5).float()