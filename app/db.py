from __future__ import annotations

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


class Base(DeclarativeBase):
    pass


def get_engine(db_url: str):
    # check_same_thread=False is required for SQLite + FastAPI threading
    return create_engine(db_url, connect_args={"check_same_thread": False})


def get_session_factory(engine):
    return sessionmaker(bind=engine, autocommit=False, autoflush=False)


def session_dependency(session_factory) -> Generator[Session, None, None]:
    db = session_factory()
    try:
        yield db
    finally:
        db.close()

