from pydantic import BaseModel, Field
from datetime import datetime

class ProductCreate(BaseModel):
    name: str
    description: str | None = None
    price: float
    in_stock: int
    sizes: str | None = None
    colors: str | None = None

class ProductUpdate(ProductCreate):
    pass

class ProductResponse(ProductCreate):
    id: int
    created_at: datetime