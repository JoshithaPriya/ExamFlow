import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "examflow-development-secret-key")

    DATABASE_PATH = os.path.join(BASE_DIR, "database", "examflow.db")

    DEBUG = True
    TESTING = False

    REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
    ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@examflow.local")
