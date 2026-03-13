from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time
from utils.logger import logger
from ml.model_loader import load_model
from database import init_db, check_db_connection

# Import routes
from routes.auth_routes import router as auth_router
from routes.user_routes import router as user_router
from routes.health_routes import router as health_router
from routes.prediction_routes import router as prediction_router
from routes.simulation_routes import router as simulation_router

app = FastAPI(
    title="AI Digital Twin Healthcare Backend",
    description="Production-ready backend for AI-powered Digital Twin Healthcare Platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    logger.info(f"{request.method} {request.url} - {response.status_code} - {process_time:.4f}s")
    return response

# Exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

# Health check endpoint
@app.get("/health-check")
async def health_check():
    db_status = "healthy" if check_db_connection() else "unhealthy"
    return {
        "status": "healthy" if db_status == "healthy" else "degraded",
        "service": "AI Digital Twin Healthcare Backend",
        "database": db_status,
        "ml_model": "loaded"
    }

# Initialize database and load ML model on startup
@app.on_event("startup")
async def startup_event():
    logger.info("Initializing database...")
    init_db()
    logger.info("Loading ML model...")
    load_model()
    logger.info("ML model loaded successfully")
    logger.info("AI Digital Twin Healthcare Backend started")

# Include routers
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(health_router)
app.include_router(prediction_router)
app.include_router(simulation_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)