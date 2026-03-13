from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas.user_schema import UserCreate, UserLogin
from schemas.auth_schema import LoginResponse
from services.auth_service import AuthService
from utils.logger import logger

router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    try:
        user = AuthService.register_user(
            db, user_data.name, user_data.email, user_data.password, user_data.role
        )
        logger.info(f"User registered: {user_data.email}")
        return {"message": "User registered successfully", "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "created_at": user.created_at
        }}
    except HTTPException as e:
        logger.error(f"Registration failed: {e.detail}")
        raise e

@router.post("/login", response_model=LoginResponse)
async def login(login_data: UserLogin, db: Session = Depends(get_db)):
    try:
        result = AuthService.login_user(db, login_data.email, login_data.password)
        logger.info(f"User logged in: {login_data.email}")
        return {
            "message": "Login successful",
            "access_token": result["access_token"],
            "token_type": result["token_type"],
            "user": result["user"]
        }
    except HTTPException as e:
        logger.error(f"Login failed: {e.detail}")
        raise e