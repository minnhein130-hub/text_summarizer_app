"""Text preprocessing helpers for the backend services layer."""

from __future__ import annotations

import logging
import re

logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """Normalize whitespace and trim leading/trailing spaces from a text string.

    The function validates the input, collapses repeated whitespace to a single
    space, and removes stray whitespace around punctuation.
    """
    validate_text(text)

    normalized = re.sub(r"\s+", " ", text.strip())
    normalized = re.sub(r"\s+([,.;:!?])", r"\1", normalized)

    logger.debug("Cleaned input text")
    return normalized


def split_sentences(text: str) -> list[str]:
    """Split text into a list of sentences based on sentence-ending punctuation.

    The implementation preserves the punctuation attached to each sentence and
    ignores empty segments created by extra whitespace.
    """
    validate_text(text)

    normalized = clean_text(text)
    sentences = [
        segment.strip()
        for segment in re.split(r"(?<=[.!?])\s+", normalized)
        if segment.strip()
    ]

    logger.debug("Split text into %d sentence(s)", len(sentences))
    return sentences


def word_count(text: str) -> int:
    """Count the number of words in a text string.

    Words are treated as sequences of letters, numbers, or apostrophes.
    """
    validate_text(text)

    normalized = clean_text(text)
    words = re.findall(r"[A-Za-z0-9']+", normalized)
    count = len(words)

    logger.debug("Counted %d word(s)", count)
    return count


def validate_text(text: str) -> None:
    """Validate that the supplied text is a non-empty string.

    Raises:
        TypeError: If the input is not a string.
        ValueError: If the input is empty or whitespace only.
    """
    if not isinstance(text, str):
        logger.error("Text validation failed: expected str, got %s", type(text).__name__)
        raise TypeError("text must be a string")

    if not text.strip():
        logger.error("Text validation failed: input is empty")
        raise ValueError("text must not be empty")

    logger.debug("Validated text input")
