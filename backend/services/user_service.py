from sqlalchemy.orm import Session
from models.user import User
from fastapi import HTTPException, status

class UserService:
    @staticmethod
    def get_user_by_id(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return user
    
    @staticmethod
    def get_user_by_email(db: Session, email: str):
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_all_users(db: Session):
        return db.query(User).all()
    
    @staticmethod
    def create_user(db: Session, name: str, email: str, password_hash: str, role: str = "user"):
        db_user = User(
            name=name,
            email=email,
            password_hash=password_hash,
            role=role
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user