import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import QuantileTransformer, OneHotEncoder
from sklearn.compose import ColumnTransformer
import os

def create_features(d):
    d = d.copy()
    d['LoanToIncomeRatio']   = (d['LoanAmount'] / (d['Income'] + 1e-6)).clip(upper=10)
    d['InterestBurden']      = d['InterestRate'] * d['LoanToIncomeRatio'] / 100
    d['CreditPerAge']        = d['CreditScore'] / (d['Age'] + 1)
    d['DTI_Income']          = d['DTIRatio'] * d['Income']
    d['EmploymentStability'] = d['MonthsEmployed'] / ((d['Age'] * 12) + 1)
    d['Log_Income']          = np.log1p(d['Income'])
    d['Log_LoanAmount']      = np.log1p(d['LoanAmount'])
    d['Log_InterestRate']    = np.log1p(d['InterestRate'])
    edu_map = {'High School':0,"Bachelor's":1,"Master's":2,'PhD':3}
    d['Education_Ordinal']   = d['Education'].map(edu_map).fillna(1).astype(int)
    d['LoanToIncome_x_Interest'] = d['LoanToIncomeRatio'] * d['InterestRate']
    d['RiskScore']           = (d['LoanToIncomeRatio'] * d['InterestRate']) / (d['CreditScore'] + 1)
    d['CreditLines_per_Income'] = d['NumCreditLines'] / (d['Log_Income'] + 1)
    d['TotalInterestLoad']   = d['LoanTerm'] * d['InterestRate']
    for c in ['HasMortgage','HasDependents','HasCoSigner']:
        d[c] = d[c].map({'Yes':1,'No':0}).fillna(0).astype(int)
    return d

# === Колонки ===
num_features = [
    'Age','Income','LoanAmount','CreditScore','MonthsEmployed','NumCreditLines',
    'InterestRate','LoanTerm','DTIRatio','LoanToIncomeRatio','InterestBurden','CreditPerAge',
    'DTI_Income','EmploymentStability','Log_Income','Log_LoanAmount','Log_InterestRate',
    'Education_Ordinal','HasMortgage','HasDependents','HasCoSigner','LoanToIncome_x_Interest',
    'RiskScore','CreditLines_per_Income','TotalInterestLoad'
]

cat_features = ['EmploymentType','MaritalStatus','LoanPurpose']

def get_preprocessor():
    return ColumnTransformer(
        transformers=[
            ('num', QuantileTransformer(n_quantiles=500, output_distribution='normal', random_state=26), num_features),
            ('cat', OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore'), cat_features)
        ]
    )

# ==================== Запуск ====================
df = pd.read_csv("Loan_default.csv")
df = df.drop(columns=['LoanID'], errors='ignore')

print("Данные загружены:", df.shape)

X_train_fe = create_features(df)

preprocessor = get_preprocessor()
preprocessor.fit(X_train_fe)

os.makedirs("models", exist_ok=True)
joblib.dump(preprocessor, "models/preprocessor.pkl")
print("✅ Preprocessor успешно создан с полной create_features!")