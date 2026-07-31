"""Document parsing API routes."""

import logging
import tempfile
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from backend.app.schemas.document import ParseDocumentResponse
from backend.app.services.document_parser import DocumentParser

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/document", tags=["documents"])
SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


@router.post("/parse", response_model=ParseDocumentResponse, status_code=status.HTTP_200_OK)
def parse_document(file: UploadFile = File(...)) -> ParseDocumentResponse:
    """Parse an uploaded document and return its extracted text."""
    logger.info("Received document upload: %s", file.filename)

    if not file.filename:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Filename is required")

    suffix = Path(file.filename).suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        logger.warning("Unsupported uploaded file type: %s", suffix)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Unsupported file type")

    temp_path: Path | None = None
    try:
        parser = DocumentParser()
        with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as temp_file:
            temp_path = Path(temp_file.name)
            temp_file.write(file.file.read())
        content = parser.parse(temp_path)
    except ValueError as exc:
        logger.warning("Invalid document upload: %s", exc)
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.exception("Document parsing failed")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

    return ParseDocumentResponse(filename=file.filename, content=content)
