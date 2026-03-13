# PostgreSQL Migration Guide

## 🚀 **Migration Steps**

### 1. **Backup Current Data (Optional)**
```bash
# If you have important MongoDB data, export it first
mongodump --uri="your-mongodb-connection-string" --out=backup/
```

### 2. **Install PostgreSQL**
- Download and install PostgreSQL from https://www.postgresql.org/download/
- Create a database: `digital_twin_health`
- Create a user with full permissions

### 3. **Update Dependencies**
```bash
# Replace requirements.txt
copy requirements_new.txt requirements.txt
pip install -r requirements.txt
```

### 4. **Replace Files**
```bash
# Replace database layer
copy database_new.py database.py

# Replace models
copy models\user_model_new.py models\user_model.py
copy models\health_model_new.py models\health_model.py  
copy models\prediction_model_new.py models\prediction_model.py

# Replace services
copy services\user_service_new.py services\user_service.py
copy services\auth_service_new.py services\auth_service.py
copy services\health_service_new.py services\health_service.py
copy services\prediction_service_new.py services\prediction_service.py

# Replace environment template
copy .env.example.new .env.example
```

### 5. **Update Environment Configuration**
```bash
# Update .env file
DATABASE_URL=postgresql://username:password@localhost:5432/digital_twin_health
SECRET_KEY=your-super-secret-key-change-in-production-min-32-chars
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 6. **Initialize Alembic**
```bash
# Initialize Alembic (already done - files provided)
# alembic init alembic

# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head
```

### 7. **Update Route Dependencies**
Update all route files to use `db: Session = Depends(get_db)` instead of MongoDB collections.

**Example for auth_routes.py:**
```python
from sqlalchemy.orm import Session
from database import get_db

@router.post("/register")
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    return AuthService.register_user(db, **user_data.dict())
```

### 8. **Test Migration**
```bash
# Start the server
python main.py

# Test health check
curl http://localhost:8000/health-check

# Test registration
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@example.com","password":"test123"}'
```

## 🔧 **Route Updates Required**

### Update all route files to use SQLAlchemy:

**auth_routes.py:**
```python
from database import get_db
from sqlalchemy.orm import Session

@router.post("/register")
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    return AuthService.register_user(db, **user_data.dict())
```

**health_routes.py:**
```python
@router.post("/add")
async def add_health_record(
    health_data: HealthRecordCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return HealthService.add_health_record(db, current_user["user_id"], **health_data.dict())
```

## 🗄️ **Database Schema**

The migration creates these tables:

```sql
-- users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    role VARCHAR DEFAULT 'user',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- health_records table  
CREATE TABLE health_records (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    bp FLOAT NOT NULL,
    glucose FLOAT NOT NULL,
    bmi FLOAT NOT NULL,
    heart_rate FLOAT NOT NULL,
    cholesterol FLOAT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- predictions table
CREATE TABLE predictions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    risk_score FLOAT NOT NULL,
    risk_level VARCHAR NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

## ✅ **Verification Checklist**

- [ ] PostgreSQL installed and running
- [ ] Database `digital_twin_health` created
- [ ] Dependencies updated (`pip install -r requirements.txt`)
- [ ] Environment variables configured
- [ ] Alembic migrations applied
- [ ] All route files updated with `db: Session = Depends(get_db)`
- [ ] Health check endpoint returns database status
- [ ] Registration/login working
- [ ] Health records can be added/retrieved
- [ ] Predictions working

## 🚨 **Troubleshooting**

### Database Connection Error
```bash
# Check PostgreSQL is running
pg_ctl status

# Test connection
psql -h localhost -U username -d digital_twin_health
```

### Migration Errors
```bash
# Reset migrations (if needed)
alembic downgrade base
alembic upgrade head
```

### Import Errors
```bash
# Ensure all new files are in place
python -c "from models.user_model import User; print('✅ Models imported successfully')"
```

## 🎯 **Final Steps**

1. Remove old MongoDB files (optional):
   - Delete old model files
   - Delete old service files  
   - Remove pymongo from requirements

2. Update documentation:
   - Update API_DOCUMENTATION.md with new database info
   - Update README.md with PostgreSQL setup

3. Test all endpoints:
   - Use Swagger UI at http://localhost:8000/docs
   - Verify all CRUD operations work
   - Check authentication flow

**Migration Complete! 🎉**