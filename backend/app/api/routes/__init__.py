"""REST API route modules."""

from fastapi import APIRouter

from backend.app.api.routes.abstractive import router as abstractive_router
from backend.app.api.routes.document import router as document_router
from backend.app.api.routes.document_processor import router as document_processor_router
from backend.app.api.routes.health import router as health_router
from backend.app.api.routes.tags import router as tags_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(abstractive_router)
api_router.include_router(document_router)
api_router.include_router(document_processor_router)
api_router.include_router(tags_router)
