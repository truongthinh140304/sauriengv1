"""
Cấu hình cho Backend API
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Cấu hình ứng dụng"""
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/durian_pest_db"
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "durian_pest_db"
    DATABASE_USER: str = "user"
    DATABASE_PASSWORD: str = "password"
    
    # Application
    APP_NAME: str = "Durian Pest Detection API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # Security
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Upload
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE: int = 10485760  # 10MB
    
    # Model
    MODEL_PATH: str = "../mo_hinh/mo_hinh_transfer_learning_mobilenet.h5"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

