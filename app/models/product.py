from sqlmodel import SQLModel, Field
from datetime import datetime

class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: str | None = None
    sizes: str | None = None
    colors: str | None = None
    price: float
    in_stock: int
    created_at: datetime = Field(default_factory=datetime.utcnow)
