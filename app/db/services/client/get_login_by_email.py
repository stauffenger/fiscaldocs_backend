from sqlmodel import select

from app.db.utils import get_session
from app.models.client import Client
from app.api.schemas.client import ClientLogin

def get_login_by_email(email: str) -> ClientLogin | None:
    with get_session() as session:
        statement = select(Client).where(Client.email == email)
        found_login = session.exec(statement).first()
        if not found_login:
            return None
        
        return ClientLogin.model_validate(found_login)
