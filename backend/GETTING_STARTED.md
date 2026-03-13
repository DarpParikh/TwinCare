## Getting Started - AI Digital Twin Healthcare Backend

### 🚀 Quick Start (5 minutes)

#### Step 1: Install Dependencies
```powershell
python -m pip install -r requirements.txt
```

#### Step 2: Setup Environment
```powershell
copy .env.example .env
```

Edit `.env` and add your MongoDB Atlas connection string:
```
MONGODB_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/digital_twin_health?retryWrites=true&w=majority
SECRET_KEY=your-secret-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

#### Step 3: Run Backend
```powershell
python quick_start.py
```

Or manually:
```powershell
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### Step 4: Access API
- **Interactive Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health-check

---

### 📚 Documentation Files

| File | Purpose |
|------|---------|
| README.md | Main documentation & features |
| SETUP.md | Detailed setup instructions |
| API_DOCUMENTATION.md | Complete API reference |
| DEPLOYMENT.md | Production deployment guide |
| PROJECT_SUMMARY.md | Project overview & architecture |
| GETTING_STARTED.md | This file - quick reference |

---

### 🔑 Key Features

✅ JWT Authentication  
✅ Role-Based Access Control (User, Doctor, Admin)  
✅ Health Records Management  
✅ AI Health Risk Prediction  
✅ Digital Twin Simulation  
✅ Health Analytics & Trends  
✅ MongoDB Integration  
✅ Clean Architecture  
✅ Production Ready  

---

### 📋 API Endpoints Summary

**Authentication**
- `POST /api/v1/auth/register` - Register user
- `POST /api/v1/auth/login` - Login user

**Health Records**
- `POST /api/v1/health/add` - Add health record
- `GET /api/v1/health/history` - Get history
- `GET /api/v1/health/latest` - Get latest

**AI Predictions**
- `POST /api/v1/predict/` - Generate prediction
- `GET /api/v1/predict/risk-distribution` - Risk stats

**Simulation**
- `POST /api/v1/simulate/risk` - Compare scenarios
- `GET /api/v1/simulate/analytics/trend` - Trends

**Users**
- `GET /api/v1/users/me` - Current user
- `GET /api/v1/users/` - All users (admin)

**System**
- `GET /health-check` - Service status

---

### 🧪 Test the API

#### 1. Register User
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

#### 2. Login
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

Copy the `access_token` from response.

#### 3. Add Health Record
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

#### 4. Get Health History
```bash
curl -X GET "http://localhost:8000/api/v1/health/history" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### 5. Generate Prediction
```bash
curl -X POST "http://localhost:8000/api/v1/predict/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "bp": 150,
    "glucose": 150,
    "bmi": 32,
    "heart_rate": 95,
    "cholesterol": 250
  }'
```

---

### 🗄️ MongoDB Atlas Setup

1. Go to https://www.mongodb.com/atlas
2. Create free account
3. Create new cluster
4. Create database user (username & password)
5. Whitelist your IP (or 0.0.0.0 for development)
6. Get connection string
7. Update `.env` with connection string

---

### 🐳 Docker Deployment

```bash
# Build image
docker build -t digital-twin-backend .

# Run container
docker run -d -p 8000:8000 --env-file .env digital-twin-backend

# View logs
docker logs -f <container_id>
```

---

### 🔧 Troubleshooting

**Issue: Module not found**
```bash
python -m pip install -r requirements.txt
```

**Issue: MongoDB connection error**
- Check connection string in .env
- Verify IP whitelist in MongoDB Atlas
- Ensure credentials are correct

**Issue: Port 8000 already in use**
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

**Issue: CORS errors**
- Update allowed origins in main.py
- Ensure frontend URL matches CORS config

---

### 📁 Project Structure

```
backend/
├── main.py                 # FastAPI app
├── config.py              # Configuration
├── database.py            # MongoDB connection
├── requirements.txt       # Dependencies
├── .env                   # Environment (local)
├── models/                # Database models
├── schemas/               # Pydantic schemas
├── routes/                # API endpoints
├── services/              # Business logic
├── utils/                 # Utilities
└── ml/                    # ML models
```

---

### 🔐 User Roles

| Role | Permissions |
|------|-------------|
| **user** | Access own health data |
| **doctor** | View patient data |
| **admin** | Full system access |

---

### 📊 Health Risk Levels

| Score | Level | Description |
|-------|-------|-------------|
| 0-30 | Low | Healthy |
| 31-60 | Medium | Monitor |
| 61-100 | High | Intervention needed |

---

### 🚀 Next Steps

1. ✅ Install dependencies
2. ✅ Setup MongoDB Atlas
3. ✅ Configure .env
4. ✅ Run backend
5. ✅ Test API endpoints
6. ✅ Deploy to production (see DEPLOYMENT.md)

---

### 📞 Support

- **API Docs**: http://localhost:8000/docs
- **Setup Issues**: See SETUP.md
- **API Reference**: See API_DOCUMENTATION.md
- **Deployment**: See DEPLOYMENT.md

---

### ✅ Checklist

- [ ] Python 3.11+ installed
- [ ] Dependencies installed
- [ ] MongoDB Atlas account created
- [ ] .env configured
- [ ] Backend running on port 8000
- [ ] API docs accessible at /docs
- [ ] Test user registered
- [ ] Health record added
- [ ] Prediction generated

**You're all set! 🎉**
