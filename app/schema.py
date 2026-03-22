from pydantic import BaseModel

class CustomerInput(BaseModel):
    tenure: int
    MonthlyCharges: float
    TotalCharges: float