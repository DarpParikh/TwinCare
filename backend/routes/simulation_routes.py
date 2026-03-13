from fastapi import APIRouter, Depends
from schemas.prediction_schema import SimulationRequest, SimulationResponse
from services.simulation_service import SimulationService
from services.health_service import HealthService
from utils.role_checker import get_current_user

router = APIRouter(prefix="/api/v1/simulate", tags=["Digital Twin Simulation"])

@router.post("/risk", response_model=SimulationResponse)
async def simulate_risk_comparison(
    simulation_data: SimulationRequest,
    current_user: dict = Depends(get_current_user)
):
    return SimulationService.simulate_risk_comparison(
        simulation_data.current_data.dict(),
        simulation_data.simulated_data.dict()
    )

@router.get("/analytics/trend")
async def get_trend_analytics(current_user: dict = Depends(get_current_user)):
    return HealthService.get_trend_data(str(current_user["_id"]))