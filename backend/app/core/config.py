"""Application configuration."""
import os
from pathlib import Path
from typing import List, Optional

from pydantic_settings import BaseSettings

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = BASE_DIR / "uploads"
EXPORTS_DIR = BASE_DIR / "exports"
MODELS_DIR = BASE_DIR / "models"

# Ensure directories exist
for dir_path in [DATA_DIR, UPLOADS_DIR, EXPORTS_DIR, MODELS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)


class Settings(BaseSettings):
    """Application settings."""
    
    # Project
    PROJECT_NAME: str = "Sentiment & Topic Analysis Dashboard"
    VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    
    # API
    API_PREFIX: str = "/api/v1"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    # CORS
    CORS_ORIGINS: List[str] = ["*"]
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        f"sqlite+aiosqlite:///{DATA_DIR}/app.db"
    )
    
    # Redis (for Celery)
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # File Upload
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "50"))
    ALLOWED_EXTENSIONS: List[str] = [".csv", ".json", ".xlsx", ".xls", ".pdf", ".docx", ".txt"]
    
    # NLP Models
    SENTIMENT_MODEL_AR: str = "CAMeL-Lab/bert-base-arabic-camelbert-mix-sentiment"
    SENTIMENT_MODEL_EN: str = "distilbert-base-uncased-finetuned-sst-2-english"
    EMBEDDING_MODEL: str = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    
    # Processing
    BATCH_SIZE: int = 32
    MAX_WORKERS: int = 4
    CHUNK_SIZE: int = 1000
    
    # Topic Modeling
    MIN_TOPICS: int = 2
    MAX_TOPICS: int = 20
    TOPIC_WORDS_COUNT: int = 10
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    RATE_LIMIT_PER_MINUTE: int = 60
    
    # Logging
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
