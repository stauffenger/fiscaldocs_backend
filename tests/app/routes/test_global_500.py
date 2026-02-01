# from fastapi import APIRouter
# from fastapi.testclient import TestClient

# def test_global_500_handler_catches_sync_exceptions():
#     from app.main import app
#     # Make a test router that always raises
#     router = APIRouter()
#     @router.get("/__sync_exception")
#     def sync_exception():
#         raise RuntimeError("Test Exception")
#     # Include the router just for this test
#     app.include_router(router)

#     try:
#         client = TestClient(app, raise_server_exceptions=False)
#         resp = client.get("/__sync_exception")
#         assert resp.status_code == 500
#         body = resp.json()
#         assert isinstance(body, dict)
#         assert body.get("error") == "Internal Server Error"
#         assert "traceback" not in body and "detail" not in body
#     finally:
#         # remove the test route to avoid side effects on later tests
#         app.router.routes = [
#             r for r in app.router.routes
#             if not getattr(r, "path", "").endswith("/__sync_exception")
#         ]


# def test_global_500_handler_catches_async_exceptions():
#     from app.main import app
#     router = APIRouter()
#     @router.get("/__async_exception")
#     async def async_exception():
#         # async path should also be caught
#         raise ValueError("Test Async Exception")

#     app.include_router(router)

#     try:
#         client = TestClient(app, raise_server_exceptions=False)
#         resp = client.get("/__async_exception")
#         assert resp.status_code == 500
#         body = resp.json()
#         assert body.get("error") == "Internal Server Error"
#     finally:
#         app.router.routes = [
#             r for r in app.router.routes
#             if not getattr(r, "path", "").endswith("/__async_exception")
#         ]
