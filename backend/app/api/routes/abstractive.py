"""Abstractive summarization API routes."""

import logging

from fastapi import APIRouter, HTTPException, status

from backend.app.api.dependencies import get_app_logger
from backend.app.schemas.summarize import (
    AbstractiveSummarizeRequest,
    AbstractiveSummarizeResponse,
)
from backend.app.services.abstractive_summarizer import AbstractiveSummarizer

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/summarize", tags=["summarization"])


@router.post("/abstractive", response_model=AbstractiveSummarizeResponse, status_code=status.HTTP_200_OK)
def summarize_abstractive(payload: AbstractiveSummarizeRequest) -> AbstractiveSummarizeResponse:
    """Generate an abstractive summary from the supplied text."""
    logger.info("Received abstractive summarization request")

    try:
        summarizer = AbstractiveSummarizer()
        summary = summarizer.summarize(payload.text, payload.summary_length)
    except ValueError as exc:
        logger.warning("Invalid summarization request: %s", exc)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.exception("Abstractive summarization failed")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc

    return AbstractiveSummarizeResponse(summary=summary)
