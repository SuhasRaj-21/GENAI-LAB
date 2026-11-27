import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview").strip()
FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "local-development-only")
SAMPLE_LIMIT = int(os.getenv("DATASET_SAMPLE_LIMIT", "25"))

