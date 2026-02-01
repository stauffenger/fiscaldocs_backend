from fastapi import APIRouter

from app.api.routes.client import register

router = APIRouter()

router.include_router(register.router)

