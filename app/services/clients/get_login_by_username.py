from app.db.services import client
from app.api.schemas.client import ClientLogin

def get_login_by_username(username: str) -> ClientLogin | None:
    return client.get_login_by_email(username)
