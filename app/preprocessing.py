import pandas as pd
import numpy as np
from sklearn.preprocessing import QuantileTransformer, OneHotEncoder
from sklearn.compose import ColumnTransformer
import joblib
import os

# =========================================================
# FEATURES
# =========================================================

NUM_FEATURES = [
    'Age',
    'Income',
    'LoanAmount',
    'CreditScore',
    'MonthsEmployed',
    'NumCreditLines',
    'InterestRate',
    'LoanTerm',
    'DTIRatio',

    'LoanToIncomeRatio',
    'InterestBurden',
    'CreditPerAge',
    'DTI_Income',
    'EmploymentStability',

    'Log_Income',
    'Log_LoanAmount',
    'Log_InterestRate',

    'Education_Ordinal',

    'HasMortgage',
    'HasDependents',
    'HasCoSigner',

    'LoanToIncome_x_Interest',
    'RiskScore',
    'CreditLines_per_Income',
    'TotalInterestLoad'
]

CAT_FEATURES = [
    'EmploymentType',
    'MaritalStatus',
    'LoanPurpose'
]


# =========================================================
# FEATURE ENGINEERING
# =========================================================

def create_features(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()

    # ------------------------------
    # Numerical Feature Engineering
    # ------------------------------

    d['LoanToIncomeRatio'] = (
        d['LoanAmount'] / (d['Income'] + 1e-6)
    ).clip(upper=10)

    d['InterestBurden'] = (
        d['InterestRate'] * d['LoanToIncomeRatio'] / 100
    )

    d['CreditPerAge'] = (
        d['CreditScore'] / (d['Age'] + 1)
    )

    d['DTI_Income'] = (
        d['DTIRatio'] * d['Income']
    )

    d['EmploymentStability'] = (
        d['MonthsEmployed'] / ((d['Age'] * 12) + 1)
    )

    d['Log_Income'] = np.log1p(d['Income'])

    d['Log_LoanAmount'] = np.log1p(d['LoanAmount'])

    d['Log_InterestRate'] = np.log1p(d['InterestRate'])

    d['LoanToIncome_x_Interest'] = (
        d['LoanToIncomeRatio'] * d['InterestRate']
    )

    d['RiskScore'] = (
        (d['LoanToIncomeRatio'] * d['InterestRate']) /
        (d['CreditScore'] + 1)
    )

    d['CreditLines_per_Income'] = (
        d['NumCreditLines'] / (d['Log_Income'] + 1)
    )

    d['TotalInterestLoad'] = (
        d['LoanTerm'] * d['InterestRate']
    )

    # ------------------------------
    # Ordinal Encoding
    # ------------------------------

    edu_map = {
        'High School': 0,
        "Bachelor's": 1,
        "Master's": 2,
        'PhD': 3
    }

    d['Education_Ordinal'] = (
        d['Education']
        .map(edu_map)
        .fillna(1)
        .astype(int)
    )

    # ------------------------------
    # Binary Encoding
    # ------------------------------

    for c in ['HasMortgage', 'HasDependents', 'HasCoSigner']:
        d[c] = (
            d[c]
            .map({'Yes': 1, 'No': 0})
            .fillna(0)
            .astype(int)
        )

    return d


# =========================================================
# PREPROCESSOR
# =========================================================

def get_preprocessor():
    """
    QuantileTransformer + OneHotEncoder
    """

    preprocessor = ColumnTransformer(
        transformers=[
            (
                'num',
                QuantileTransformer(
                    n_quantiles=500,
                    output_distribution='normal',
                    random_state=26
                ),
                NUM_FEATURES
            ),

            (
                'cat',
                OneHotEncoder(
                    drop='first',
                    sparse_output=False,
                    handle_unknown='ignore'
                ),
                CAT_FEATURES
            )
        ]
    )

    return preprocessor


# =========================================================
# PREPROCESS INPUT
# =========================================================

def preprocess_input(
    input_dict: dict,
    preprocessor=None
) -> np.ndarray:
    """
    Принимает словарь с данными пользователя
    и возвращает готовый numpy array для модели
    """

    df = pd.DataFrame([input_dict])

    # Feature Engineering
    df = create_features(df)

    # Load preprocessor if needed
    if preprocessor is None:
        preprocessor = joblib.load("models/preprocessor.pkl")

    # Transform
    X_processed = preprocessor.transform(df)

    return X_processed.astype(np.float32)