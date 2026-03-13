import sys
import os

print("Testing backend imports...")

try:
    from config import get_settings
    print("[OK] Config loaded")
    
    from database import get_database
    print("[OK] Database module loaded")
    
    from utils.logger import logger
    print("[OK] Logger loaded")
    
    from utils.password_handler import hash_password
    print("[OK] Password handler loaded")
    
    from utils.jwt_handler import create_access_token
    print("[OK] JWT handler loaded")
    
    from ml.model_loader import get_ml_model
    print("[OK] ML model loader loaded")
    
    from models.user_model import UserModel
    print("[OK] User model loaded")
    
    from schemas.user_schema import UserCreate
    print("[OK] User schema loaded")
    
    from services.auth_service import AuthService
    print("[OK] Auth service loaded")
    
    from routes.auth_routes import router as auth_router
    print("[OK] Auth routes loaded")
    
    from main import app
    print("[OK] FastAPI app loaded")
    
    print("\n[SUCCESS] All imports successful! Backend is ready to run.")
    print("\nTo start the backend, run:")
    print("  python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload")
    print("\nOr use the run.bat script on Windows")
    
except Exception as e:
    print(f"\n[ERROR] {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
