from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

@router.get("/health-check", summary="Health check for system monitoring")
def health_check():
    return JSONResponse(status_code=200, content={"status": "ok"})
