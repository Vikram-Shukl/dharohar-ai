import os
from pathlib import Path

API_DIR = Path(__file__).resolve().parents[2]          # apps/api
REPO_DIR = API_DIR.parents[1]                          # repo root
DATA_DIR = API_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
DEMO_DIR = DATA_DIR / "demo"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()
# VM demo route: key lives in Muse Secure Vault (custom.gemini connector);
# the app calls a helper that uses a surrogate, never the real key.
GEMINI_CONNECTOR = os.getenv("GEMINI_CONNECTOR", "").strip() in ("1", "true", "yes")
GEMINI_CONNECTOR_HELPER = os.getenv(
    "GEMINI_CONNECTOR_HELPER",
    str(Path.home() / "workspace/custom-connectors/custom.gemini/bin/gemini_call.py")).strip()
ADMIN_TOKEN = os.getenv("ADMIN_TOKEN", "demo-admin")
# Automated Sampark email filing (see services/sampark_email.py). Read live
# from env there so tests/deploys can toggle without restart of imports.
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587") or "587")
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASS = os.getenv("SMTP_PASS", "")  # Gmail App Password, never in code/logs
SMTP_FROM = os.getenv("SMTP_FROM", "")
SAMPARK_EMAIL = os.getenv("SAMPARK_EMAIL", "rajsampark@rajasthan.gov.in")
RATE_LIMIT_PER_HOUR = int(os.getenv("RATE_LIMIT_PER_HOUR", "60"))
MAX_UPLOAD_BYTES = 8 * 1024 * 1024
CORS_ORIGINS = [o.strip() for o in os.getenv(
    "CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000,http://localhost:3000").split(",") if o.strip()]


def db_path() -> Path:
    p = os.getenv("DHAROHAR_DB_PATH", "").strip()
    if p:
        return Path(p)
    url = os.getenv("DATABASE_URL", "").strip()
    if url.startswith("sqlite:///"):
        return Path(url[len("sqlite:///"):])
    # Postgres DATABASE_URL is accepted in config but not required for the
    # hackathon MVP; SQLite remains the default store (documented deviation).
    return DATA_DIR / "dharohar.db"
