"""Abstractive summarization service backed by Hugging Face BART."""

from __future__ import annotations

import logging
from typing import Any, Literal

from transformers import pipeline

from backend.app.services.preprocessing import clean_text, validate_text

logger = logging.getLogger(__name__)

SummaryLength = Literal["short", "medium", "long"]
SUMMARY_LENGTH_PRESETS: dict[SummaryLength, dict[str, int]] = {
    "short": {"max_length": 80, "min_length": 20},
    "medium": {"max_length": 130, "min_length": 30},
    "long": {"max_length": 200, "min_length": 45},
}


class AbstractiveSummarizer:
    """Generate abstractive summaries with the Hugging Face BART CNN model."""

    SUPPORTED_MODEL = "facebook/bart-large-cnn"

    def __init__(self, model_name: str = SUPPORTED_MODEL) -> None:
        if model_name != self.SUPPORTED_MODEL:
            logger.error("Unsupported model requested: %s", model_name)
            raise ValueError(f"Unsupported model: {model_name}")

        self.model_name = model_name
        self._pipeline: Any | None = None

    def _get_pipeline(self) -> Any:
        """Load the Hugging Face summarization pipeline lazily."""
        if self._pipeline is None:
            logger.debug("Loading Hugging Face summarization pipeline")
            self._pipeline = build_pipeline(
                "summarization",
                model=self.model_name,
                device=None,
            )
        return self._pipeline

    def summarize(self, text: str, summary_length: SummaryLength = "medium") -> str:
        """Generate an abstractive summary for the supplied text."""
        validate_text(text)

        if summary_length not in SUMMARY_LENGTH_PRESETS:
            valid = ", ".join(sorted(SUMMARY_LENGTH_PRESETS))
            raise ValueError(f"Unsupported summary length: {summary_length}. Choose one of: {valid}")

        cleaned_text = clean_text(text)
        config = SUMMARY_LENGTH_PRESETS[summary_length]
        logger.debug("Generating abstractive summary with length %s", summary_length)

        try:
            result = self._get_pipeline()(
                cleaned_text,
                max_length=config["max_length"],
                min_length=config["min_length"],
                do_sample=False,
            )
        except Exception as exc:  # pragma: no cover - defensive logging
            logger.exception("Abstractive summarization failed")
            raise RuntimeError("Failed to generate abstractive summary") from exc

        if not result:
            raise RuntimeError("No summary generated")

        return result[0]["summary_text"]


def build_pipeline(task: str, model: str, device: str | None = None) -> Any:
    """Create a Hugging Face pipeline for text summarization."""
    try:
        return pipeline(task=task, model=model, device=device)
    except Exception as exc:  # pragma: no cover - defensive logging
        logger.exception("Failed to initialize Hugging Face pipeline")
        raise RuntimeError("Unable to load Hugging Face model") from exc
