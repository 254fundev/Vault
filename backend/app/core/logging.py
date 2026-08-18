import logging
from fastapi import FastAPI, Request
import uuid

LOG = logging.getLogger("uvicorn.error")

def setup_logging(app: FastAPI):

    @app.middleware("http")
    async def add_request_id(request: Request, call_next):
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response
