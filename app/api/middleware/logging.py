import json
from typing import Any
from time import time_ns as crono

from fastapi import Depends
from starlette.requests import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.config import settings
from app.core.enums import LogStatus
from app.core.logger import log_event

REDACTED_MASK = "*****"
LOG_SENSITIVE_KEYS = frozenset({"password", "client_secret", "secret"})

def log_action(action: str):
    def _logger():
        log_event("Action", action, LogStatus.ACTION)
    return Depends(_logger)

def _try_decode_json(data : bytes) -> Any:
    if not data:
        return None
    try:
        return json.loads(data)
    except:
        return str(data)

def remove_sensitive_content(data: Any) -> Any:
    if isinstance(data, bytes):
        data = _try_decode_json(data)

    if isinstance(data, list):
        return [remove_sensitive_content(item) for item in data]
    elif isinstance(data, dict):
        return {
            key: REDACTED_MASK if key.lower() in LOG_SENSITIVE_KEYS else remove_sensitive_content(value)
            for key, value in data.items()
        }

    return data

class LogMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        t0 = crono()
        req_id = request.state.req_id
        method = request.method
        path = request.url.path
        query_params = dict(request.query_params)
        body = b""
        if method in ["POST", "PUT", "PATCH"]:
            body = await request.body()
            request._body = body

        formatted_body = remove_sensitive_content(body)
        log = {
            "reqID": req_id,
            "method": method,
            "path": path,
            "query": query_params,
            "body": formatted_body,
            "channel": settings.SERVER_CHANNEL,
        }
        log_event("Incoming Request", log, LogStatus.REQUEST)
        response = await call_next(request)
        t1 = crono()

        log = {
            **log,
            "status_code": response.status_code,
            "time_start": t0,
            "time_end": t1,
            "duration_ms": (t1 - t0) / 1e6,
            "size_in": request.headers.get("content-length", "?"),
        }

        log_event("Time Analysis", f"{request.method} {request.url.path} ({req_id}) - {log['duration_ms']} ms", LogStatus.REQUEST)
        log_event("Completed Request", log, LogStatus.REQUEST)

        return response