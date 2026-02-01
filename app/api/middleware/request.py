from starlette.middleware.base import BaseHTTPMiddleware

from backend.app.core.utils.context import generate_request_id

class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        req_id = generate_request_id()
        request.state.req_id = req_id
        return await call_next(request)
