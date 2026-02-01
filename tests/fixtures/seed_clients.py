import pytest
from sqlalchemy import select

from app.models.client import Client
from app.core.security.bcrypt_tools import hash_password

@pytest.fixture
def seed_test_user(db_session):
    email = "test@example.com"
    plaintext = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"

    stmt = select(Client).where(Client.email == email)
    existing = db_session.exec(stmt).first()
    if existing:
        db_session.delete(existing)
        db_session.commit()

    user = Client(
        first_name="Seed",
        last_name="User",
        email=email,
        password=hash_password(plaintext),
        phone="1234567890",
        date_of_birth="1990-01-01",
        gender=None,
        city="Sao Paulo",
        district="Centro",
        state="SP",
        marketing_opt_in=True
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    yield {"username": email, "password": plaintext}

    db_session.delete(user)
    db_session.commit()

