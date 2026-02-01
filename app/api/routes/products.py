from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.models.product import Product
from app.api.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.db.utils import get_session

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=list[ProductResponse])
def list_products():
    with get_session() as session:
        return session.exec(select(Product)).all()

@router.post("/", response_model=ProductResponse)
def create_product(data: ProductCreate):
    with get_session() as session:
        new = Product(**data.model_dump())
        session.add(new)
        session.commit()
        session.refresh(new)
        return new

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):
    with get_session() as session:
        product = session.get(Product, product_id)
        if not product:
            raise HTTPException(404, "Not found")
        return product

@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, data: ProductUpdate):
    with get_session() as session:
        product = session.get(Product, product_id)
        if not product:
            raise HTTPException(404, "Not found")
        for key, value in data.model_dump().items():
            setattr(product, key, value)
        session.add(product)
        session.commit()
        session.refresh(product)
        return product

@router.delete("/{product_id}")
def delete_product(product_id: int):
    with get_session() as session:
        product = session.get(Product, product_id)
        if not product:
            raise HTTPException(404, "Not found")
        session.delete(product)
        session.commit()
        return {"ok": True}
