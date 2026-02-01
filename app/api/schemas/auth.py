from dataclasses import dataclass
from pydantic import BaseModel, Field, EmailStr

@dataclass
class Principal:
    kind: str 
    id: str
    scopes: set[str]

class PasswordLogin(BaseModel):
    username: EmailStr
    password: str = Field(min_length=64, max_length=64)
