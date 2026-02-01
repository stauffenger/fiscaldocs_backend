from fastapi import APIRouter
from app.api.routes import auth, system, client, products

router = APIRouter()

router.include_router(auth.router)
router.include_router(system.router)
router.include_router(client.router)
router.include_router(products.router)