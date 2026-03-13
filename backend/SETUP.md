## AI Digital Twin Healthcare Backend - Setup Guide

### Prerequisites
- Python 3.11+
- MongoDB Atlas account
- pip (Python package manager)

### Step 1: Install Dependencies

Open PowerShell or Command Prompt in the backend folder and run:

```powershell
python -m pip install --upgrade pip
python -m pip install fastapi uvicorn pymongo python-jose passlib python-multipart pydantic pydantic-settings python-dotenv numpy cryptography
```

Or use the provided setup script:
```powershell
.\setup.bat
```

### Step 2: Configure Environment

1. Copy `.env.example` to `.env`:
```powershell
copy .env.example .env
```

2. Edit `.env` with your MongoDB Atlas credentials:
```
MONGODB_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/digital_twin_health?retryWrites=true&w=majority
SECRET_KEY=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Step 3: MongoDB Atlas Setup

1. Go to https://www.mongodb.com/atlas
2. Create a free account
3. Create a new cluster
4. Create a database user with username and password
5. Whitelist your IP address (or 0.0.0.0 for development)
6. Get the connection string and update `.env`

### Step 4: Run the Backend

Option A - Using uvicorn directly:
```powershell
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Option B - Using the run script:
```powershell
.\run.bat
```

Option C - Using Python directly:
```powershell
python main.py
```

### Step 5: Verify Backend is Running

1. Open browser and go to: http://localhost:8000/docs
2. You should see the interactive API documentation
3. Check health: http://localhost:8000/health-check

### API Endpoints

**Authentication:**
- POST /api/v1/auth/register - Register new user
- POST /api/v1/auth/login - Login user

**Health Records:**
- POST /api/v1/health/add - Add health record
- GET /api/v1/health/history - Get health history
- GET /api/v1/health/latest - Get latest record

**AI Predictions:**
- POST /api/v1/predict/ - Generate health risk prediction
- GET /api/v1/predict/risk-distribution - Get risk statistics

**Digital Twin Simulation:**
- POST /api/v1/simulate/risk - Compare risk scenarios
- GET /api/v1/simulate/analytics/trend - Get trend data

**Users:**
- GET /api/v1/users/me - Get current user
- GET /api/v1/users/ - Get all users (admin only)

### Testing the API

1. Register a user:
```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "role": "user"
  }'
```

2. Login:
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

3. Add health record (use token from login):
```bash
curl -X POST "http://localhost:8000/api/v1/health/add" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "bp": 120,
    "glucose": 100,
    "bmi": 24,
    "heart_rate": 72,
    "cholesterol": 200
  }'
```

### Troubleshooting

**MongoDB Connection Error:**
- Verify connection string in .env
- Check IP whitelist in MongoDB Atlas
- Ensure database user credentials are correct

**Port Already in Use:**
```powershell
# Change port in command
python -m uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

**Module Not Found:**
```powershell
# Reinstall dependencies
python -m pip install -r requirements.txt
```

### Production Deployment

See README.md for Docker and AWS deployment instructions.
