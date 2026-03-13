## API Documentation - AI Digital Twin Healthcare Backend

### Base URL
```
http://localhost:8000/api/v1
```

### Authentication
All protected endpoints require JWT token in Authorization header:
```
Authorization: Bearer <your_access_token>
```

---

## Authentication Endpoints

### Register User
**POST** `/auth/register`

Request:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "role": "user"
}
```

Response (201):
```json
{
  "message": "User registered successfully",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "role": "user",
    "created_at": "2024-03-13T14:30:00"
  }
}
```

### Login User
**POST** `/auth/login`

Request:
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

Response (200):
```json
{
  "message": "Login successful",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "role": "user",
    "created_at": "2024-03-13T14:30:00"
  }
}
```

---

## Health Records Endpoints

### Add Health Record
**POST** `/health/add`

Headers:
```
Authorization: Bearer <token>
```

Request:
```json
{
  "bp": 120,
  "glucose": 100,
  "bmi": 24,
  "heart_rate": 72,
  "cholesterol": 200
}
```

Response (200):
```json
{
  "id": "507f1f77bcf86cd799439012",
  "user_id": "507f1f77bcf86cd799439011",
  "bp": 120,
  "glucose": 100,
  "bmi": 24,
  "heart_rate": 72,
  "cholesterol": 200,
  "timestamp": "2024-03-13T14:35:00"
}
```

### Get Health History
**GET** `/health/history?limit=50`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
[
  {
    "id": "507f1f77bcf86cd799439012",
    "user_id": "507f1f77bcf86cd799439011",
    "bp": 120,
    "glucose": 100,
    "bmi": 24,
    "heart_rate": 72,
    "cholesterol": 200,
    "timestamp": "2024-03-13T14:35:00"
  }
]
```

### Get Latest Health Record
**GET** `/health/latest`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
{
  "id": "507f1f77bcf86cd799439012",
  "user_id": "507f1f77bcf86cd799439011",
  "bp": 120,
  "glucose": 100,
  "bmi": 24,
  "heart_rate": 72,
  "cholesterol": 200,
  "timestamp": "2024-03-13T14:35:00"
}
```

### Get Patient Health History (Doctor/Admin)
**GET** `/health/patient/{user_id}/history?limit=50`

Headers:
```
Authorization: Bearer <doctor_or_admin_token>
```

Response (200): Same as health history

---

## AI Prediction Endpoints

### Generate Health Risk Prediction
**POST** `/predict/`

Headers:
```
Authorization: Bearer <token>
```

Request:
```json
{
  "bp": 150,
  "glucose": 150,
  "bmi": 32,
  "heart_rate": 95,
  "cholesterol": 250
}
```

Response (200):
```json
{
  "id": "507f1f77bcf86cd799439013",
  "user_id": "507f1f77bcf86cd799439011",
  "risk_score": 72.5,
  "risk_level": "High",
  "contributing_factors": [
    "High Blood Pressure",
    "High Glucose",
    "High BMI",
    "High Cholesterol"
  ],
  "timestamp": "2024-03-13T14:40:00"
}
```

### Get Risk Distribution
**GET** `/predict/risk-distribution`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
{
  "Low": 15,
  "Medium": 32,
  "High": 8
}
```

---

## Digital Twin Simulation Endpoints

### Simulate Risk Comparison
**POST** `/simulate/risk`

Headers:
```
Authorization: Bearer <token>
```

Request:
```json
{
  "current_data": {
    "bp": 150,
    "glucose": 150,
    "bmi": 32,
    "heart_rate": 95,
    "cholesterol": 250
  },
  "simulated_data": {
    "bp": 120,
    "glucose": 100,
    "bmi": 28,
    "heart_rate": 75,
    "cholesterol": 200
  }
}
```

Response (200):
```json
{
  "current_risk": 72.5,
  "simulated_risk": 35.2,
  "difference": -37.3,
  "difference_percentage": -51.4,
  "recommendation": "Significant improvement expected with these changes"
}
```

### Get Trend Analytics
**GET** `/simulate/analytics/trend`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
[
  {
    "id": "507f1f77bcf86cd799439012",
    "user_id": "507f1f77bcf86cd799439011",
    "bp": 120,
    "glucose": 100,
    "bmi": 24,
    "heart_rate": 72,
    "cholesterol": 200,
    "timestamp": "2024-03-13T14:35:00"
  }
]
```

---

## User Endpoints

### Get Current User
**GET** `/users/me`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
{
  "id": "507f1f77bcf86cd799439011",
  "name": "John Doe",
  "email": "john@example.com",
  "role": "user",
  "created_at": "2024-03-13T14:30:00"
}
```

### Get All Users (Admin Only)
**GET** `/users/`

Headers:
```
Authorization: Bearer <admin_token>
```

Response (200):
```json
[
  {
    "id": "507f1f77bcf86cd799439011",
    "name": "John Doe",
    "email": "john@example.com",
    "role": "user",
    "created_at": "2024-03-13T14:30:00"
  }
]
```

### Get User by ID (Doctor/Admin)
**GET** `/users/{user_id}`

Headers:
```
Authorization: Bearer <doctor_or_admin_token>
```

Response (200): Same as get current user

---

## Health Check Endpoint

### Check Service Status
**GET** `/health-check`

Response (200):
```json
{
  "status": "healthy",
  "service": "AI Digital Twin Healthcare Backend"
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Email already registered"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid or expired token"
}
```

### 403 Forbidden
```json
{
  "detail": "Insufficient permissions"
}
```

### 404 Not Found
```json
{
  "detail": "User not found"
}
```

### 503 Service Unavailable
```json
{
  "detail": "Database connection unavailable"
}
```

---

## User Roles

- **user**: Can access own health data and predictions
- **doctor**: Can view patient data and health records
- **admin**: Full system access

---

## Rate Limiting

No rate limiting implemented. For production, add rate limiting middleware.

---

## CORS

Enabled for:
- http://localhost:5173
- http://127.0.0.1:5173

Update in `main.py` for production domains.
