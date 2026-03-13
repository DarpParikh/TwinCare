import numpy as np

class SimpleHealthModel:
    """Simple rule-based health risk model"""
    
    def predict_proba(self, X):
        """Predict health risk probability"""
        # X is expected to be [[bp, glucose, bmi, heart_rate, cholesterol]]
        bp, glucose, bmi, heart_rate, cholesterol = X[0]
        
        # Simple risk calculation based on thresholds
        risk_factors = 0
        
        if bp > 140: risk_factors += 0.25
        if glucose > 140: risk_factors += 0.25
        if bmi > 30: risk_factors += 0.2
        if heart_rate > 100: risk_factors += 0.15
        if cholesterol > 240: risk_factors += 0.15
        
        # Return probability for [low_risk, high_risk]
        high_risk_prob = min(risk_factors, 0.95)
        low_risk_prob = 1 - high_risk_prob
        
        return np.array([[low_risk_prob, high_risk_prob]])

# Global model instance
_model = SimpleHealthModel()

def load_model():
    """Load the health risk model"""
    global _model
    return _model

def get_ml_model():
    """Get the loaded ML model"""
    global _model
    return _model