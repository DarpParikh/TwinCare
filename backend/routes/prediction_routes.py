from fastapi import APIRouter, Depends
from schemas.prediction_schema import PredictionRequest, PredictionResponse
from services.prediction_service import PredictionService
from utils.role_checker import get_current_user

router = APIRouter(prefix="/api/v1/predict", tags=["AI Predictions"])

@router.post("/", response_model=PredictionResponse)
async def predict_health_risk(
    prediction_data: PredictionRequest,
    current_user: dict = Depends(get_current_user)
):
    return PredictionService.predict_health_risk(
        str(current_user["_id"]),
        prediction_data.bp,
        prediction_data.glucose,
        prediction_data.bmi,
        prediction_data.heart_rate,
        prediction_data.cholesterol
    )

@router.get("/risk-distribution")
async def get_risk_distribution(current_user: dict = Depends(get_current_user)):
    return PredictionService.get_risk_distribution()