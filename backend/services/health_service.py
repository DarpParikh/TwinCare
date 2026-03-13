from sqlalchemy.orm import Session
from sqlalchemy import desc
from models.health_record import HealthRecord
from models.user import User
from fastapi import HTTPException, status
from utils.logger import logger

class HealthService:
    @staticmethod
    def add_health_record(db: Session, user_id: int, bp: float, glucose: float, 
                         bmi: float, heart_rate: float, cholesterol: float):
        health_record = HealthRecord(
            user_id=user_id,
            bp=bp,
            glucose=glucose,
            bmi=bmi,
            heart_rate=heart_rate,
            cholesterol=cholesterol
        )
        db.add(health_record)
        db.commit()
        db.refresh(health_record)
        
        logger.info(f"Health record added for user {user_id}")
        return health_record
    
    @staticmethod
    def get_health_history(db: Session, user_id: int, skip: int = 0, limit: int = 10):
        records = db.query(HealthRecord).filter(
            HealthRecord.user_id == user_id
        ).order_by(desc(HealthRecord.created_at)).offset(skip).limit(limit).all()
        
        return records
    
    @staticmethod
    def get_latest_health_record(db: Session, user_id: int):
        record = db.query(HealthRecord).filter(
            HealthRecord.user_id == user_id
        ).order_by(desc(HealthRecord.created_at)).first()
        
        if not record:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No health records found"
            )
        
        return record
    
    @staticmethod
    def get_patient_health_history(db: Session, patient_id: int, skip: int = 0, limit: int = 10):
        # Verify patient exists
        patient = db.query(User).filter(User.id == patient_id).first()
        if not patient:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Patient not found"
            )
        
        records = db.query(HealthRecord).filter(
            HealthRecord.user_id == patient_id
        ).order_by(desc(HealthRecord.created_at)).offset(skip).limit(limit).all()
        
        return records