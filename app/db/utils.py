from sqlmodel import create_engine, Session

from app.core.config import settings

_engine = None

def get_engine():
    global _engine
    if _engine is None:
        _engine = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True,
            echo=False,
        )
    return _engine

def get_session() -> Session:
    engine = get_engine()
    return Session(engine)
