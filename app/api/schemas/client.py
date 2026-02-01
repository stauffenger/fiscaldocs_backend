from typing import List
from datetime import date
from pydantic import BaseModel, EmailStr, Field, ConfigDict

from app.core.enums import Gender

class Location(BaseModel):
    district: str = Field(description="Neighborhood.")
    city: str = Field(description="City name.")
    state: str = Field(
        pattern=r"^[A-Z]{2}$",
        description="State abbreviation (UF) - 2 uppercase letters.",
        examples=["SP", "RJ"]
    )

class Client(BaseModel):
    first_name: str = Field(min_length=1, max_length=50)
    last_name: str = Field(min_length=1, max_length=50)
    email: EmailStr
    password: str = Field(min_length=64, max_length=64)
    scopes: str

    phone: str | None = None
    gender: Gender | None = None
    date_of_birth: date | None = None
    location: Location | None = None
    marketing_opt_in: bool = Field(
        default=False,
        description="Whether the client has opted in to receive marketing communications."
)

    model_config = ConfigDict(from_attributes=True)

class ClientResponse(Client):
    id: int
    password: str = Field(exclude=True)

    model_config = ConfigDict(from_attributes=True)

class ClientLogin(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    scopes: str

    model_config = ConfigDict(from_attributes=True)