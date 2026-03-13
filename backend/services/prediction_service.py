from sqlalchemy.orm import Session
from sqlalchemy import func
from models.prediction import Prediction
from models.health_record import HealthRecord
from fastapi import HTTPException, status
from utils.logger import logger

class PredictionService:
    @staticmethod
    def generate_prediction(db: Session, user_id: int, bp: float, glucose: float, 
                          bmi: float, heart_rate: float, cholesterol: float):
        # Calculate risk score (same ML logic as before)
        risk_score = PredictionService._calculate_risk_score(bp, glucose, bmi, heart_rate, cholesterol)
        risk_level = PredictionService._get_risk_level(risk_score)
        
        # Save prediction
        prediction = Prediction(
            user_id=user_id,
            risk_score=risk_score,
            risk_level=risk_level
        )
        db.add(prediction)
        db.commit()
        db.refresh(prediction)
        
        logger.info(f"Prediction generated for user {user_id}: {risk_score}")
        return {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "contributing_factors": PredictionService._get_contributing_factors(bp, glucose, bmi, heart_rate, cholesterol)
        }
    
    @staticmethod
    def get_risk_distribution(db: Session):
        # Get risk level distribution
        distribution = db.query(
            Prediction.risk_level,
            func.count(Prediction.id).label('count')
        ).group_by(Prediction.risk_level).all()
        
        result = {"Low": 0, "Medium": 0, "High": 0}
        for risk_level, count in distribution:
            result[risk_level] = count
        
        return result
    
    @staticmethod
    def _calculate_risk_score(bp: float, glucose: float, bmi: float, heart_rate: float, cholesterol: float) -> float:
        # Same ML logic as before
        score = 0
        
        # Blood pressure risk
        if bp > 140: score += 25
        elif bp > 120: score += 15
        
        # Glucose risk
        if glucose > 126: score += 25
        elif glucose > 100: score += 15
        
        # BMI risk
        if bmi > 30: score += 20
        elif bmi > 25: score += 10
        
        # Heart rate risk
        if heart_rate > 100: score += 15
        elif heart_rate < 60: score += 10
        
        # Cholesterol risk
        if cholesterol > 240: score += 15
        elif cholesterol > 200: score += 10
        
        return min(score, 100)
    
    @staticmethod
    def _get_risk_level(score: float) -> str:
        if score >= 70: return "High"
        elif score >= 40: return "Medium"
        else: return "Low"
    
    @staticmethod
    def _get_contributing_factors(bp: float, glucose: float, bmi: float, heart_rate: float, cholesterol: float) -> list:
        factors = []
        
        if bp > 140: factors.append("High blood pressure")
        if glucose > 126: factors.append("High glucose levels")
        if bmi > 30: factors.append("Obesity")
        if heart_rate > 100: factors.append("High heart rate")
        if cholesterol > 240: factors.append("High cholesterol")
        
        return factors