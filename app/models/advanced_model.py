import torch
import torch.nn as nn
from typing import List
import numpy as np
class LoanDefaultDNN(nn.Module):
    def __init__(self, input_dim: int, hidden_dims: List[int], dropout: float = 0.3):
        super().__init__()
        
        layers = []
        prev_dim = input_dim
        
        for dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, dim))
            layers.append(nn.BatchNorm1d(dim))
            layers.append(nn.LeakyReLU(0.01))
            layers.append(nn.Dropout(dropout))
            prev_dim = dim
        
        layers.append(nn.Linear(prev_dim, 1))
        
        self.net = nn.Sequential(*layers)   # ← было self.network, теперь self.net
    
    def forward(self, x):
        return self.net(x)                  # ← тоже поменяй


def load_advanced_ensemble(path: str = "models/advanced_ensemble.pt", device: str = "cpu"):
    """
    Загружает ансамбль из 5 моделей
    """
    checkpoint = torch.load(path, map_location=device)
    
    ensemble_config = checkpoint["ensemble_config"]
    models_state_dict = checkpoint["models_state_dict"]
    input_dim = checkpoint["input_dim"]

    models = []
    for cfg, state_dict in zip(ensemble_config, models_state_dict):
        model = LoanDefaultDNN(
            input_dim=input_dim,
            hidden_dims=cfg["hidden"],
            dropout=cfg["dropout"]
        )
        model.load_state_dict(state_dict)
        model.to(device)
        model.eval()
        models.append(model)

    return models, input_dim


def predict_ensemble(models: list, X: torch.Tensor, device: str = "cpu") -> float:
    """
    Делает предсказание ансамблем (усреднение вероятностей)
    """
    X = X.to(device)
    probs = []
    
    with torch.no_grad():
        for model in models:
            logits = model(X)
            prob = torch.sigmoid(logits).cpu().numpy().flatten()[0]
            probs.append(prob)
    
    # Усредняем вероятности (как было в v8)
    avg_prob = float(np.mean(probs))
    return avg_prob