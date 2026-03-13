from ml.model_loader import get_ml_model
import numpy as np

class SimulationService:
    @staticmethod
    def simulate_risk_comparison(current_data: dict, simulated_data: dict):
        model = get_ml_model()
        
        # Prepare current data
        current_input = np.array([[
            current_data["bp"], current_data["glucose"], current_data["bmi"],
            current_data["heart_rate"], current_data["cholesterol"]
        ]])
        
        # Prepare simulated data
        simulated_input = np.array([[
            simulated_data["bp"], simulated_data["glucose"], simulated_data["bmi"],
            simulated_data["heart_rate"], simulated_data["cholesterol"]
        ]])
        
        # Generate predictions
        current_risk = float(model.predict_proba(current_input)[0][1] * 100)
        simulated_risk = float(model.predict_proba(simulated_input)[0][1] * 100)
        
        # Calculate difference
        difference = simulated_risk - current_risk
        difference_percentage = (difference / current_risk) * 100 if current_risk > 0 else 0
        
        # Generate recommendation
        if difference < -10:
            recommendation = "Significant improvement expected with these changes"
        elif difference < 0:
            recommendation = "Moderate improvement expected"
        elif difference < 10:
            recommendation = "Minimal impact expected"
        else:
            recommendation = "These changes may increase health risks"
        
        return {
            "current_risk": current_risk,
            "simulated_risk": simulated_risk,
            "difference": difference,
            "difference_percentage": difference_percentage,
            "recommendation": recommendation
        }