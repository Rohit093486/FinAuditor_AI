"""FastAPI app entrypoint."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.api.routes import router
from backend.core.config import get_settings
from backend.core.logging import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    configure_logging(settings.log_level)
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.include_router(router, prefix=settings.api_prefix)
    return app


app = create_app()
