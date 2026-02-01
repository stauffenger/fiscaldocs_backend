import traceback

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.enums import LogStatus
from app.core.logger import log_event
from app.api.middleware.logging import remove_sensitive_content

def register_exception_handlers(app: FastAPI):
    @app.exception_handler(Exception)
    async def _unhandled_error(request: Request, exc: Exception):
        req_id = request.state.req_id
        method = request.method
        path = request.url.path
        query_params = dict(request.query_params)
        body = b""
        if method in ["POST", "PUT", "PATCH"]:
            body = await request.body()
            request._body = body

        formatted_body = remove_sensitive_content(body)
        stack = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
        log_event("Unhandled exception", {
            "reqID": req_id,
            "method": method,
            "path": path,
            "query": query_params,
            "body": formatted_body,
            "channel": settings.SERVER_CHANNEL,
            "error": str(exc),
            "traceback": stack,
        }, LogStatus.ERROR)
        return JSONResponse(
            status_code=500,
            content={"error": "Internal Server Error"},
        )
