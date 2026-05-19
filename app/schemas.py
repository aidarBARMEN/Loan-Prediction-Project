from pydantic import BaseModel, Field
from typing import Literal

from pydantic import BaseModel, Field
from typing import Literal

from pydantic import BaseModel, Field
from typing import Literal

class LoanInput(BaseModel):
    Age: int = Field(..., ge=18, le=100)
    Income: int = Field(..., ge=15000, le=200000)
    LoanAmount: int = Field(..., ge=5000, le=300000)
    CreditScore: int = Field(..., ge=300, le=850)
    MonthsEmployed: int = Field(..., ge=0, le=150)
    NumCreditLines: int = Field(..., ge=1, le=10)
    InterestRate: float = Field(..., ge=2.0, le=30.0)
    LoanTerm: int
    DTIRatio: float = Field(..., ge=0.1, le=1.0)
    
    # === Education ===
    Education: Literal["High School", "Bachelor's", "Master's", "PhD"]

    EmploymentType: Literal["Full-time", "Part-time", "Self-employed", "Unemployed"]
    MaritalStatus: Literal["Single", "Married", "Divorced"]
    LoanPurpose: Literal["Home", "Auto", "Education", "Business", "Other"]
    
    HasMortgage: int = Field(..., ge=0, le=1)
    HasDependents: int = Field(..., ge=0, le=1)
    HasCoSigner: int = Field(..., ge=0, le=1)
    class Config:
        json_schema_extra = {
            "example": {
                "Age": 35,
                "Income": 75000,
                "LoanAmount": 150000,
                "CreditScore": 680,
                "MonthsEmployed": 48,
                "NumCreditLines": 3,
                "InterestRate": 12.5,
                "LoanTerm": 36,
                "DTIRatio": 0.45,
                "EmploymentType": "Full-time",
                "MaritalStatus": "Married",
                "LoanPurpose": "Home",
                "HasMortgage": 1,
                "HasDependents": 1,
                "HasCoSigner": 0
            }
        }