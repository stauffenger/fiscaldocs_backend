from passlib.hash import bcrypt

from app.core.config import settings

def hash_password(plaintext: str) -> str:
    return bcrypt.hash(plaintext + settings.PASSWORD_PEPPER)

def verify_password(plaintext: str, stored_hash: str) -> bool:
    return bcrypt.verify(plaintext + settings.PASSWORD_PEPPER, stored_hash)
