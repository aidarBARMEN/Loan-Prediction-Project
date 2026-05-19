from fastapi import FastAPI, HTTPException
import torch
import numpy as np
from app.schemas import LoanInput
from app.preprocessing import preprocess_input
from app.models.advanced_model import load_advanced_ensemble, predict_ensemble

app = FastAPI(
    title="Loan Default Prediction API",
    description="API для предсказания вероятности дефолта по кредиту (модель из v8)",
    version="1.0"
)

# === Загружаем модель при старте приложения ===
print("Загрузка ансамбля модели...")
models, input_dim = load_advanced_ensemble("models/advanced_ensemble.pt")
print(f"Загружено {len(models)} моделей ансамбля. input_dim = {input_dim}")


@app.get("/")
def root():
    return {"message": "Loan Default Prediction API is running"}


@app.post("/predict")
def predict_loan_default(input_data: LoanInput):
    try:
        # Преобразуем Pydantic модель в словарь
        input_dict = input_data.dict()
        
        # Предобработка
        X_processed = preprocess_input(input_dict)
        X_tensor = torch.tensor(X_processed)
        
        # Предсказание ансамблем
        default_prob = predict_ensemble(models, X_tensor)
        
        # Интерпретация
        approval_chance = (1 - default_prob) * 100
        risk_level = "Низкий" if default_prob < 0.3 else "Средний" if default_prob < 0.6 else "Высокий"
        
        return {
            "probability_of_default": round(default_prob, 4),
            "approval_chance_percent": round(approval_chance, 2),
            "risk_level": risk_level,
            "model": "Advanced Ensemble (v8)"
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))