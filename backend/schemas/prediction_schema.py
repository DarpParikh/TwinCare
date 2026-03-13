from pydantic import BaseModel, Field
from typing import List

class PredictionRequest(BaseModel):
    bp: int = Field(..., ge=60, le=200)
    glucose: float = Field(..., ge=50, le=400)
    bmi: float = Field(..., ge=10, le=60)
    heart_rate: int = Field(..., ge=40, le=200)
    cholesterol: float = Field(..., ge=100, le=400)

class PredictionResponse(BaseModel):
    id: str
    user_id: str
    risk_score: float
    risk_level: str
    contributing_factors: List[str]
    timestamp: str

class SimulationRequest(BaseModel):
    current_data: PredictionRequest
    simulated_data: PredictionRequest

class SimulationResponse(BaseModel):
    current_risk: float
    simulated_risk: float
    difference: float
    difference_percentage: float
    recommendation: str
