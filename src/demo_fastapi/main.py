import logging
import time
from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

from demo_fastapi.constants.app import REQUEST_LOG, UNHANDLED_ERROR_LOG
from demo_fastapi.core.config import CORS_ORIGINS
from demo_fastapi.core.logging import setup_logging
from demo_fastapi.routers import projects, tags, tasks, users

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title="TaskHub")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    start = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception:
        logger.exception(UNHANDLED_ERROR_LOG, request.method, request.url.path)
        raise

    duration_ms = (time.perf_counter() - start) * 1000
    logger.info(
        REQUEST_LOG,
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )

    return response


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(users.router, prefix="/api")
app.include_router(projects.router, prefix="/api")
app.include_router(tasks.router, prefix="/api")
app.include_router(tags.router, prefix="/api")
