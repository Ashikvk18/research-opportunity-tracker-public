"""Database engine, session factory, and FastAPI dependency.

`check_same_thread=False` is required so SQLite connections can be shared
across FastAPI's threadpool when running the dev server.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.config import settings

# Engine bound to the configured DATABASE_URL (SQLite by default).
engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Yield a SQLAlchemy session for a request, closing it afterwards."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
