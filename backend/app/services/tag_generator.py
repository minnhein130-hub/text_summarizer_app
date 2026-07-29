"""Automatic tag generation service backed by KeyBERT."""

from __future__ import annotations

import logging
from typing import Any

from keybert import KeyBERT

from backend.app.services.preprocessing import clean_text, validate_text

logger = logging.getLogger(__name__)


class TagGenerator:
    """Generate topical keywords from input text with KeyBERT."""

    DEFAULT_MODEL = "distilbert-base-nli-mean-tokens"

    def __init__(self, model_name: str = DEFAULT_MODEL) -> None:
        self.model_name = model_name
        self._model: Any | None = None

    def _get_model(self) -> Any:
        """Load the KeyBERT model lazily."""
        if self._model is None:
            logger.debug("Loading KeyBERT model")
            self._model = build_keybert_model(model=self.model_name)
        return self._model

    def generate_tags(self, text: str, top_n: int = 5) -> list[tuple[str, float]]:
        """Generate the top keywords and their relevance scores for the text."""
        validate_text(text)

        if not isinstance(top_n, int):
            logger.error("Invalid top_n value: %s", type(top_n).__name__)
            raise TypeError("top_n must be an integer")

        if top_n <= 0:
            logger.error("Invalid top_n value: %d", top_n)
            raise ValueError("top_n must be greater than zero")

        cleaned_text = clean_text(text)
        logger.debug("Generating tags for cleaned text")

        try:
            keywords = self._get_model()(cleaned_text, top_n=top_n)
        except Exception as exc:  # pragma: no cover - defensive logging
            logger.exception("KeyBERT tag generation failed")
            raise RuntimeError("Failed to generate keywords") from exc

        return [(keyword, float(score)) for keyword, score in keywords]


def build_keybert_model(model: str = "distilbert-base-nli-mean-tokens") -> Any:
    """Create a KeyBERT model instance."""
    try:
        return KeyBERT(model=model)
    except Exception as exc:  # pragma: no cover - defensive logging
        logger.exception("Failed to initialize KeyBERT model")
        raise RuntimeError("Unable to load KeyBERT model") from exc
