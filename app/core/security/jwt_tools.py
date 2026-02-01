import time, uuid, jwt

from app.core.config import settings

def sign_access(sub: str, ent: str, scope: str) -> str:
    now = int(time.time())
    claims = {
        "iss": "erp-api",
        "aud": "erp-api",
        "sub": sub,
        "ent": ent,
        "scope": scope,
        "iat": now,
        "exp": now + settings.ACCESS_TTL,
        "jti": uuid.uuid4().hex,
    }
    return jwt.encode(claims, settings.KEYSET[settings.CURRENT_KID], algorithm=settings.JWT_ALG, headers={"kid": settings.CURRENT_KID})
