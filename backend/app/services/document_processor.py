"""Document processing service orchestrating parsing, summarization, and tagging."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

from backend.app.services.abstractive_summarizer import AbstractiveSummarizer
from backend.app.services.document_parser import DocumentParser
from backend.app.services.extractive_summarizer import summarize_text as summarize_extractively
from backend.app.services.tag_generator import TagGenerator

logger = logging.getLogger(__name__)

SUPPORTED_SUMMARY_LENGTHS = {"short", "medium", "long"}


@dataclass(frozen=True)
class DocumentProcessingResult:
    """Structured output from the document processing pipeline."""

    extracted_text: str
    summary: str
    generated_tags: dict[str, list[tuple[str, float]]]


class DocumentProcessor:
    """Process a document by extracting text, creating a summary, and generating tags."""

    SUPPORTED_SUMMARY_METHODS = {"extractive", "abstractive"}
    SUPPORTED_TAG_BACKENDS = {"keybert", "yake", "rake"}

    def __init__(self) -> None:
        self.parser = DocumentParser()
        self.abstractive_summarizer = AbstractiveSummarizer()

    def process_document(
        self,
        file_path: str | Path,
        summary_method: str = "extractive",
        tag_backends: list[str] | None = None,
        summary_length: str = "medium",
    ) -> DocumentProcessingResult:
        """Parse a document, summarize its contents, and generate tags."""
        if summary_method not in self.SUPPORTED_SUMMARY_METHODS:
            logger.error("Unsupported summary method requested: %s", summary_method)
            raise ValueError(f"Unsupported summary method: {summary_method}")

        if summary_length not in SUPPORTED_SUMMARY_LENGTHS:
            logger.error("Unsupported summary length requested: %s", summary_length)
            raise ValueError(f"Unsupported summary length: {summary_length}")

        resolved_backends = tag_backends or ["keybert"]
        invalid_backends = [backend for backend in resolved_backends if backend not in self.SUPPORTED_TAG_BACKENDS]
        if invalid_backends:
            logger.error("Unsupported tag backend(s): %s", invalid_backends)
            raise ValueError(f"Unsupported tag backend(s): {invalid_backends}")

        logger.info("Processing document %s using %s summary", file_path, summary_method)

        try:
            extracted_text = self.parser.parse(file_path)
        except (ValueError, RuntimeError) as exc:
            logger.exception("Failed to parse document %s", file_path)
            raise RuntimeError(f"Failed to parse document: {file_path}") from exc

        try:
            summary = self._summarize(extracted_text, summary_method, summary_length)
        except Exception as exc:  # pragma: no cover - defensive logging
            logger.exception("Summary generation failed for %s", file_path)
            raise RuntimeError("Failed to generate summary") from exc

        generated_tags: dict[str, list[tuple[str, float]]] = {}
        for backend in resolved_backends:
            try:
                tag_generator = TagGenerator(backend=backend)
                generated_tags[backend] = tag_generator.generate_tags(extracted_text)
            except Exception as exc:  # pragma: no cover - defensive logging
                logger.exception("Tag generation failed for backend %s", backend)
                raise RuntimeError(f"Failed to generate tags with backend {backend}") from exc

        return DocumentProcessingResult(
            extracted_text=extracted_text,
            summary=summary,
            generated_tags=generated_tags,
        )

    def _summarize(self, text: str, summary_method: str, summary_length: str = "medium") -> str:
        """Create a summary using the requested method."""
        if summary_method == "extractive":
            sentences = summarize_extractively(text, summary_length=summary_length)
            return "\n".join(sentences)

        return self.abstractive_summarizer.summarize(text, summary_length)
