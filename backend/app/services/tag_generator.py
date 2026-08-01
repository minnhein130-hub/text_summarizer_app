"""Automatic tag generation service backed by KeyBERT, YAKE, or RAKE."""

from __future__ import annotations

import logging
from typing import Any

from keybert import KeyBERT
from rake_nltk import Rake
from yake import KeywordExtractor

from backend.app.services.preprocessing import clean_text, validate_text

logger = logging.getLogger(__name__)


class TagGenerator:
    """Generate topical keywords from input text with KeyBERT, YAKE, or RAKE."""

    DEFAULT_MODEL = "distilbert-base-nli-mean-tokens"
    SUPPORTED_BACKENDS = {"keybert", "yake", "rake"}

    def __init__(
        self,
        model_name: str = DEFAULT_MODEL,
        backend: str = "keybert",
    ) -> None:
        if backend not in self.SUPPORTED_BACKENDS:
            logger.error("Unsupported backend requested: %s", backend)
            raise ValueError(f"Unsupported backend: {backend}")

        self.model_name = model_name
        self.backend = backend
        self._model: Any | None = None

    def _get_model(self) -> Any:
        """Load the selected keyword model lazily."""
        if self._model is None:
            if self.backend == "keybert":
                logger.debug("Loading KeyBERT model")
                self._model = build_keybert_model(self.model_name)

            elif self.backend == "yake":
                logger.debug("Loading YAKE model")
                self._model = build_yake_model()

            else:
                logger.debug("Loading RAKE model")
                self._model = build_rake_model()

        return self._model

    def generate_tags(
        self,
        text: str,
        top_n: int = 5,
    ) -> list[tuple[str, float]]:
        """Generate the top keywords and their relevance scores."""

        validate_text(text)

        if not isinstance(top_n, int):
            raise TypeError("top_n must be an integer")

        if top_n <= 0:
            raise ValueError("top_n must be greater than zero")

        cleaned_text = clean_text(text)

        try:
            if self.backend == "keybert":
                keywords = self._get_model().extract_keywords(
                    cleaned_text,
                    top_n=top_n,
                )

            elif self.backend == "yake":
                keywords = self._get_model().extract_keywords(
                    cleaned_text
                )
                keywords = keywords[:top_n]

            else:
                model = self._get_model()
                model.extract_keywords_from_text(cleaned_text)

                ranked = model.get_ranked_phrases_with_scores()

                keywords = [
                    (phrase, float(score))
                    for score, phrase in ranked[:top_n]
                ]

        except Exception as exc:
            logger.exception(
                "Tag generation failed for backend %s",
                self.backend,
            )
            raise RuntimeError(
                "Failed to generate keywords"
            ) from exc

        return [
            (keyword, float(score))
            for keyword, score in keywords
        ]


def build_keybert_model(
    model: str = "distilbert-base-nli-mean-tokens",
) -> KeyBERT:
    """Create a KeyBERT model."""
    try:
        return KeyBERT(model=model)

    except Exception as exc:
        logger.exception("Failed to initialize KeyBERT model")
        raise RuntimeError(
            "Unable to load KeyBERT model"
        ) from exc


def build_yake_model() -> KeywordExtractor:
    """Create a YAKE keyword extractor."""
    try:
        return KeywordExtractor(
            lan="en",
            top=10,
        )

    except Exception as exc:
        logger.exception("Failed to initialize YAKE model")
        raise RuntimeError(
            "Unable to load YAKE model"
        ) from exc


def build_rake_model() -> Rake:
    """Create a RAKE keyword extractor."""
    try:
        return Rake()

    except Exception as exc:
        logger.exception("Failed to initialize RAKE model")
        raise RuntimeError(
            "Unable to load RAKE model"
        ) from exc