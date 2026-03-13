from sqlalchemy.orm import Session
from models.user import User
from services.user_service import UserService
from utils.password_handler import hash_password, verify_password
from utils.jwt_handler import create_access_token
from fastapi import HTTPException, status
from utils.logger import logger

class AuthService:
    @staticmethod
    def register_user(db: Session, name: str, email: str, password: str, role: str = "user"):
        # Check if user already exists
        existing_user = UserService.get_user_by_email(db, email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create new user
        password_hash = hash_password(password)
        user = UserService.create_user(db, name, email, password_hash, role)
        
        logger.info(f"User registered: {email}")
        return user
    
    @staticmethod
    def login_user(db: Session, email: str, password: str):
        # Get user by email
        user = UserService.get_user_by_email(db, email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Create access token
        token_data = {
            "user_id": str(user.id),
            "email": user.email,
            "role": user.role
        }
        access_token = create_access_token(token_data)
        logger.info(f"User logged in: {email}")
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": user.role,
                "created_at": user.created_at
            }
        }