@echo off
echo Installing dependencies...
python -m pip install --upgrade pip
python -m pip install fastapi uvicorn pymongo python-jose passlib python-multipart pydantic pydantic-settings python-dotenv numpy cryptography
echo Dependencies installed successfully!
pause
