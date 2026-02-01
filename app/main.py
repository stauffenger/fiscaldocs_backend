from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.routes import router as api_router
from app.core.logger import log_event, setup_logging
from app.api.errors import register_exception_handlers
from app.api.middleware.logging import LogMiddleware
from app.api.middleware.request import RequestIDMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    log_event("Server", "Starting up the backend server...")
    yield
    log_event("Server", "Shutting down the backend server...")


app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version="0.0.1",
    lifespan=lifespan,
    debug=True,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)
app.add_middleware(LogMiddleware)
app.add_middleware(RequestIDMiddleware)
app.include_router(api_router)
