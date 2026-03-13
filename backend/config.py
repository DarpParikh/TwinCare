from pydantic_settings import BaseSettings
from functools import lru_cache
from pydantic import validator

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str = "your-super-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    @validator('DATABASE_URL')
    def validate_database_url(cls, v):
        if not v or not v.startswith('postgresql://'):
            raise ValueError('DATABASE_URL must be a valid PostgreSQL connection string')
        return v
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache()
def get_settings():
    return Settings()
