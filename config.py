"""Configuration settings for the application"""

import os
from dotenv import load_dotenv

load_dotenv()

API_TITLE = "Hospital Reports AI Analysis"
API_VERSION = "1.0.0"
API_DESCRIPTION = "AI-powered system to analyze hospital reports and generate insights"

HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", 8000))
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

MODEL_CACHE_DIR = os.getenv("MODEL_CACHE_DIR", "./models")
USE_GPU = os.getenv("USE_GPU", "False").lower() == "true"

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = "logs/app.log"

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/reports.db")

CORS_ORIGINS = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8000",
]

if os.getenv("ENVIRONMENT") == "production":
    CORS_ORIGINS = os.getenv("ALLOWED_ORIGINS", "").split(",")
