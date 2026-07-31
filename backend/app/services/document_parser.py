"""Document parsing service for TXT, DOCX, and PDF files."""

from __future__ import annotations

import logging
from pathlib import Path

from docx import Document as docx_document
from pypdf import PdfReader

logger = logging.getLogger(__name__)


class DocumentParser:
    """Parse supported document formats into plain text."""

    SUPPORTED_EXTENSIONS = {".pdf": "pdf", ".docx": "docx", ".txt": "txt"}

    def parse(self, file_path: str | Path) -> str:
        """Extract text from a supported document file."""
        path = Path(file_path)
        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            logger.error("Unsupported file type: %s", extension)
            raise ValueError(f"Unsupported file type: {extension}")

        try:
            if extension == ".txt":
                return self._parse_txt(path)
            if extension == ".docx":
                return self._parse_docx(path)
            return self._parse_pdf(path)
        except Exception as exc:  # pragma: no cover - defensive logging
            logger.exception("Failed to parse document: %s", path)
            raise RuntimeError(f"Failed to parse document: {path}") from exc

    def _parse_txt(self, path: Path) -> str:
        """Read plain text from a TXT file."""
        with path.open("r", encoding="utf-8") as handle:
            return handle.read().strip()

    def _parse_docx(self, path: Path) -> str:
        """Extract text from a DOCX file."""
        document = docx_document(path)
        paragraphs = [paragraph.text for paragraph in document.paragraphs if paragraph.text.strip()]
        return "\n".join(paragraphs)

    def _parse_pdf(self, path: Path) -> str:
        """Extract text from a PDF file."""
        reader = PdfReader(path)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(page for page in pages if page)
