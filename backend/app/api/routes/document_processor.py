"""Document processing API routes."""

from __future__ import annotations

import logging
import tempfile
from pathlib import Path
from typing import Any

from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status
from pydantic import BaseModel

from backend.app.services.document_parser import DocumentParser
from backend.app.services.document_processor import DocumentProcessor

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/process-document", tags=["document_processing"])

SUPPORTED_SUMMARIZERS = {"extractive", "abstractive"}
SUPPORTED_TAGGERS = {"keybert", "yake", "rake"}


class ProcessDocumentResponse(BaseModel):
    """Response schema for document processing requests."""

    filename: str
    text: str
    summary: str
    tags: list[dict[str, Any]]


@router.post("", response_model=ProcessDocumentResponse, status_code=status.HTTP_200_OK)
async def process_document(
    file: UploadFile = File(...),
    summarizer_type: str = Form(default="extractive"),
    tagger_type: str = Form(default="keybert"),
    summary_length: str = Form(default="medium"),
) -> ProcessDocumentResponse:
    """Process an uploaded document and return extracted text, summary, and tags."""
    logger.info("Received document processing request for %s", file.filename)

    if not file.filename:
        logger.warning("Upload missing filename")
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Filename is required")

    if summarizer_type not in SUPPORTED_SUMMARIZERS:
        logger.warning("Unsupported summarizer type: %s", summarizer_type)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Invalid summarizer type")

    if tagger_type not in SUPPORTED_TAGGERS:
        logger.warning("Unsupported tagger type: %s", tagger_type)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Invalid tagger type")

    if summary_length not in {"short", "medium", "long"}:
        logger.warning("Unsupported summary length: %s", summary_length)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Invalid summary length")

    contents = await file.read()
    if not contents:
        logger.warning("Received empty file upload: %s", file.filename)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="File is empty")

    suffix = Path(file.filename).suffix.lower()
    if suffix not in DocumentParser.SUPPORTED_EXTENSIONS:
        logger.warning("Unsupported uploaded file type: %s", suffix)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Unsupported file type")

    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp_file:
            temp_path = Path(temp_file.name)
            temp_file.write(contents)

        processor = DocumentProcessor()
        result = processor.process_document(
            temp_path,
            summary_method=summarizer_type,
            tag_backends=[tagger_type],
            summary_length=summary_length,
        )
    except ValueError as exc:
        logger.warning("Document processing request invalid: %s", exc)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.exception("Document processing failed")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

    tags = [{"keyword": keyword, "score": score} for keyword, score in result.generated_tags[tagger_type]]
    return ProcessDocumentResponse(
        filename=file.filename,
        text=result.extracted_text,
        summary=result.summary,
        tags=tags,
    )
