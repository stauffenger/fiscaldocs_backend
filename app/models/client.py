from datetime import date
from sqlmodel import SQLModel, Field

from app.core.enums import Gender

class Client(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    first_name: str = Field(index=True, max_length=50)
    last_name: str = Field(index=True, max_length=50)
    email: str = Field(index=True, unique=True)
    password: str
    scopes: str = Field(default="")

    phone: str | None = None
    gender: Gender | None = None
    date_of_birth: date | None = None

    district: str | None = None
    city: str | None = None
    state: str | None = Field(default=None, max_length=2, min_length=2)

    marketing_opt_in: bool = False