import pytest
from sqlmodel import SQLModel

from app.db.utils import get_session, get_engine

@pytest.fixture(scope="session")
def create_test_db():
    engine = get_engine()
    # Create all tables
    SQLModel.metadata.create_all(engine)
    yield get_session()
    # Drop all after session ends
    SQLModel.metadata.drop_all(engine)


@pytest.fixture
def db_session(create_test_db):
    session = create_test_db
    yield session
    session.rollback()
    session.close()

