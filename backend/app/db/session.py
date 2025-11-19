from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


def get_database_url() -> str:
    if settings.DATABASE_URL:
        return settings.DATABASE_URL
    # Fallback for local dev
    return settings.SQLITE_URL or "sqlite:///./legal_chatbot.db"


engine = create_engine(get_database_url(), future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)