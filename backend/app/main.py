"""FastAPI application entry point."""

from fastapi import FastAPI

from backend.app.api.routes import api_router
from backend.app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    debug=settings.debug,
)


@app.on_event("startup")
async def startup_event() -> None:
    """Initialize application state during startup."""
    app.state.startup_complete = True


app.include_router(api_router, prefix=settings.api_prefix)
