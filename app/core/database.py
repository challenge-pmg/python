from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

from app.core.config import get_settings

settings = get_settings()

engine: Engine = create_engine(
    settings.database_url(),
    pool_size=settings.DB_POOL_MIN,
    max_overflow=max(settings.DB_POOL_MAX - settings.DB_POOL_MIN, 0),
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def warmup_query() -> None:
    sql = "select 1 from dual" if engine.dialect.name == "oracle" else "select 1"
    with engine.connect() as conn:
        conn.execute(text(sql))
