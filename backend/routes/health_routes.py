from fastapi import APIRouter, Depends, Query
from schemas.health_schema import HealthRecordCreate, HealthRecordResponse, HealthHistoryResponse
from services.health_service import HealthService
from utils.role_checker import get_current_user, require_role
from typing import List

router = APIRouter(prefix="/api/v1/health", tags=["Health Records"])

@router.post("/add", response_model=HealthRecordResponse)
async def add_health_record(
    health_data: HealthRecordCreate,
    current_user: dict = Depends(get_current_user)
):
    return HealthService.add_health_record(
        str(current_user["_id"]),
        health_data.bp,
        health_data.glucose,
        health_data.bmi,
        health_data.heart_rate,
        health_data.cholesterol
    )

@router.get("/history", response_model=List[HealthRecordResponse])
async def get_health_history(
    limit: int = Query(50, ge=1, le=100),
    current_user: dict = Depends(get_current_user)
):
    return HealthService.get_health_history(str(current_user["_id"]), limit)

@router.get("/latest", response_model=HealthRecordResponse)
async def get_latest_health_record(current_user: dict = Depends(get_current_user)):
    return HealthService.get_latest_health_record(str(current_user["_id"]))

@router.get("/patient/{user_id}/history", response_model=List[HealthRecordResponse])
async def get_patient_health_history(
    user_id: str,
    limit: int = Query(50, ge=1, le=100),
    current_user: dict = Depends(require_role(["doctor", "admin"]))
):
    return HealthService.get_health_history(user_id, limit)