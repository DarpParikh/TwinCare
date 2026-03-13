from fastapi import APIRouter, Depends
from schemas.user_schema import UserResponse
from services.user_service import UserService
from utils.role_checker import get_current_user, require_role
from typing import List

router = APIRouter(prefix="/api/v1/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    return UserService.get_user_by_id(str(current_user["_id"]))

@router.get("/", response_model=List[UserResponse])
async def get_all_users(current_user: dict = Depends(require_role(["admin"]))):
    return UserService.get_all_users()

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str, current_user: dict = Depends(require_role(["admin", "doctor"]))):
    return UserService.get_user_by_id(user_id)