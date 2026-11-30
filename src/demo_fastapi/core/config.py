import os
from pathlib import Path

from dotenv import load_dotenv

from demo_fastapi.constants.app import DEFAULT_CORS_ORIGINS, DEFAULT_LOG_LEVEL
from demo_fastapi.constants.email import (
    DEFAULT_SMTP_FROM,
    DEFAULT_SMTP_HOST,
    DEFAULT_SMTP_PORT,
)
from demo_fastapi.constants.message import (
    DATABASE_URL_NOT_FOUND,
    SECRET_KEY_NOT_FOUND,
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]
load_dotenv(PROJECT_ROOT / ".env")

SECRET_KEY = os.getenv("SECRET_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

SMTP_HOST = os.getenv("SMTP_HOST", DEFAULT_SMTP_HOST)
SMTP_PORT = int(os.getenv("SMTP_PORT", DEFAULT_SMTP_PORT))
SMTP_FROM = os.getenv("SMTP_FROM", DEFAULT_SMTP_FROM)
REDIS_URL = os.getenv("REDIS_URL")

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", DEFAULT_CORS_ORIGINS).split(",")
]
LOG_LEVEL = os.getenv("LOG_LEVEL", DEFAULT_LOG_LEVEL)

if not DATABASE_URL:
    raise RuntimeError(DATABASE_URL_NOT_FOUND)

if not SECRET_KEY:
    raise RuntimeError(SECRET_KEY_NOT_FOUND)
