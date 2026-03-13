from pydantic import BaseModel, Field
from typing import List

class HealthRecordCreate(BaseModel):
    bp: int = Field(..., ge=60, le=200, description="Blood pressure")
    glucose: float = Field(..., ge=50, le=400, description="Glucose level")
    bmi: float = Field(..., ge=10, le=60, description="Body Mass Index")
    heart_rate: int = Field(..., ge=40, le=200, description="Heart rate")
    cholesterol: float = Field(..., ge=100, le=400, description="Cholesterol level")

class HealthRecordResponse(BaseModel):
    id: str
    user_id: str
    bp: int
    glucose: float
    bmi: float
    heart_rate: int
    cholesterol: float
    timestamp: str

class HealthHistoryResponse(BaseModel):
    records: List[HealthRecordResponse]
    total: int
