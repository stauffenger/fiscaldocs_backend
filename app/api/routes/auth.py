from fastapi import APIRouter, HTTPException

from app.services import clients
from app.api.schemas.auth import PasswordLogin
from app.core.security.jwt_tools import sign_access
from app.core.security.bcrypt_tools import verify_password

router = APIRouter()

@router.post("/auth/password")
def token_password(body: PasswordLogin):
    user = clients.get_login_by_username(body.username)
    if not user or not verify_password(body.password, user.password):
        raise HTTPException(401, "Invalid credentials")

    scope = user.scopes
    token = sign_access(sub=str(user.id), ent="user", scope=scope)
    return {"access_token": token, "token_type": "bearer", "expires_in": 600, "scope": scope}