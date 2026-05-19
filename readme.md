# 🏦 Loan Default Prediction System

**End-to-End Deep Learning Application** for predicting loan default probability using PyTorch Neural Network Ensemble.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-2.4%2B-EE4C2C?style=flat&logo=pytorch)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?style=flat&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38-FF4B4B?style=flat&logo=streamlit)

---

## 📖 Overview

This project is a complete machine learning web application that predicts the **probability of loan default** for bank customers. 

The system uses an **ensemble of 5 Deep Neural Networks** trained with advanced techniques (Feature Engineering, Quantile Transformation, and threshold optimization). The application consists of:

- **FastAPI** backend (REST API)
- **Streamlit** interactive frontend
- **PyTorch** model serving

The project was developed as the final assignment for the course **"Practical Introduction to Machine Learning"** at **Kazakhstan-British Technical University (KBTU)**.

---

## ✨ Key Features

- Predicts **probability of default** with high accuracy
- Returns **approval chance** and **risk level**
- Uses **ensemble of 5 neural networks** for robust predictions
- Clean and user-friendly web interface
- REST API available for external integration
- One-click launch script for Windows (`start_app.bat`)
- Proper data preprocessing and feature engineering pipeline

---

## 🛠 Tech Stack

| Layer          | Technology                  |
|----------------|-----------------------------|
| Model          | PyTorch (DNN Ensemble)      |
| Backend        | FastAPI                     |
| Frontend       | Streamlit                   |
| Preprocessing  | scikit-learn + pandas       |
| Language       | Python                      |

---

## 📁 Project Structure
loan_default_app/
├── app/                      # FastAPI backend
│   ├── main.py
│   ├── schemas.py
│   ├── preprocessing.py
│   └── models/
│       └── advanced_model.py
├── streamlit_app/
│   └── app.py                # Streamlit frontend
├── models/                   # Trained model artifacts
│   ├── preprocessor.pkl
│   └── advanced_ensemble.pt
├── start_app.bat             # One-click launcher
├── requirements.txt
└── README.md


---

## 🚀 Quick Start (Windows)

### Option 1: One-Click Launch (Recommended)

1. Clone the repository
2. Double-click on **`start_app.bat`**
3. Wait a few seconds — both FastAPI and Streamlit will start automatically

### Option 2: Manual Launch

```bash
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run FastAPI (Terminal 1)
python -m uvicorn app.main:app --reload --port 8000

# 4. Run Streamlit (Terminal 2)
streamlit run streamlit_app/app.py

Access the Application

Streamlit Interface: http://localhost:8501
FastAPI Documentation: http://localhost:8000/docs


📡 API Endpoint
POST /predict
Request Example:
{
  "Age": 35,
  "Income": 87000,
  "LoanAmount": 250000,
  "CreditScore": 680,
  ...
}
Response Example:
JSON{
  "probability_of_default": 0.3011,
  "approval_chance_percent": 69.9,
  "risk_level": "Medium",
  "model": "Advanced Ensemble (v8)"
}
👨‍🎓 Author & Credits

Student: Aitzhanov Aidar
University: Kazakhstan-British Technical University (KBTU)
Course: Practical Introduction to Machine Learning
Instructor: Issagali Konysbayev


📄 License
This project was created for educational purposes as part of the university course.

🙏 Acknowledgments
Special thanks to Issagali Konysbayev for teaching and guidance throughout the Machine Learning course.

---
