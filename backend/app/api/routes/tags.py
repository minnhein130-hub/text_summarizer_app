"""Tag generation API routes."""

import logging

from fastapi import APIRouter, HTTPException, status

from backend.app.schemas.tags import GenerateTagsRequest, GenerateTagsResponse
from backend.app.services.tag_generator import TagGenerator

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/tags", tags=["tags"])


@router.post("/generate", response_model=GenerateTagsResponse, status_code=status.HTTP_200_OK)
def generate_tags(payload: GenerateTagsRequest) -> GenerateTagsResponse:
    """Generate keywords for the supplied text using the selected backend."""
    logger.info("Received tag generation request")

    try:
        generator = TagGenerator(backend=payload.backend)
        tags = generator.generate_tags(payload.text, top_n=payload.top_n)
    except ValueError as exc:
        logger.warning("Invalid tag generation request: %s", exc)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.exception("Tag generation failed")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc

    return GenerateTagsResponse(tags=[[keyword, score] for keyword, score in tags])
