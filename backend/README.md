# AI Digital Twin Healthcare Backend

Production-ready backend for AI-powered Digital Twin Healthcare Platform built with FastAPI and MongoDB Atlas.

## Features

- 🔐 JWT Authentication with Role-Based Access Control (RBAC)
- 🏥 Health Records Management
- 🤖 AI-Powered Health Risk Prediction
- 🔄 Digital Twin Simulation Engine
- 📊 Health Analytics and Trends
- 🛡️ Security Best Practices
- 📝 Structured Logging
- 🧪 Clean Architecture

## Tech Stack

- **FastAPI** - Modern Python web framework
- **MongoDB Atlas** - Cloud database
- **JWT** - Authentication tokens
- **Bcrypt** - Password hashing
- **Scikit-learn** - ML model loading
- **Pydantic** - Data validation

## Quick Start

### 1. Clone and Setup

```bash
cd backend
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
cp .env.example .env
```

Edit `.env` with your MongoDB Atlas credentials:

```env
MONGODB_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/digital_twin_health?retryWrites=true&w=majority
SECRET_KEY=your-super-secret-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 3. MongoDB Atlas Setup

1. Create account at [MongoDB Atlas](https://www.mongodb.com/atlas)
2. Create new cluster
3. Create database user
4. Whitelist IP addresses
5. Get connection string
6. Update `MONGODB_URI` in `.env`

### 4. Run Application

```bash
python main.py
```

Or with uvicorn:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## API Documentation

Access interactive API docs at: `http://localhost:8000/docs`

## User Roles

- **user**: Access own health data
- **doctor**: View patient data
- **admin**: Full system access

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register user
- `POST /api/v1/auth/login` - Login user

### Health Records
- `POST /api/v1/health/add` - Add health record
- `GET /api/v1/health/history` - Get health history
- `GET /api/v1/health/latest` - Get latest record

### AI Predictions
- `POST /api/v1/predict/` - Generate health risk prediction
- `GET /api/v1/predict/risk-distribution` - Get risk statistics

### Digital Twin Simulation
- `POST /api/v1/simulate/risk` - Compare risk scenarios
- `GET /api/v1/simulate/analytics/trend` - Get trend data

### Users
- `GET /api/v1/users/me` - Get current user
- `GET /api/v1/users/` - Get all users (admin only)

## Production Deployment

### Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:

```bash
docker build -t digital-twin-backend .
docker run -p 8000:8000 --env-file .env digital-twin-backend
```

### AWS Deployment

1. **EC2 Instance**:
   - Launch Ubuntu instance
   - Install Python 3.11
   - Clone repository
   - Install dependencies
   - Run with systemd service

2. **Environment Variables**:
   ```bash
   export MONGODB_URI="your-atlas-uri"
   export SECRET_KEY="production-secret-key"
   ```

3. **Reverse Proxy** (Nginx):
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

### Security Checklist

- ✅ Use strong SECRET_KEY in production
- ✅ Enable HTTPS with SSL certificates
- ✅ Restrict CORS origins
- ✅ Use environment variables for secrets
- ✅ Enable MongoDB Atlas IP whitelist
- ✅ Regular security updates
- ✅ Monitor logs and errors

## Development

### Project Structure

```
backend/
├── main.py              # FastAPI app entry point
├── config.py            # Configuration settings
├── database.py          # MongoDB connection
├── requirements.txt     # Dependencies
├── .env.example        # Environment template
├── models/             # Database models
├── schemas/            # Pydantic schemas
├── routes/             # API endpoints
├── services/           # Business logic
├── utils/              # Utilities
└── ml/                 # ML model files
```

### Adding New Features

1. Create schema in `schemas/`
2. Add model in `models/`
3. Implement service in `services/`
4. Create routes in `routes/`
5. Include router in `main.py`

## Health Check

Check service status: `GET /health-check`

## Logging

Logs are structured and include:
- Request/response times
- Authentication events
- Error tracking
- Performance metrics

## Support

For issues and questions, check the API documentation at `/docs` endpoint.