"""Extractive summarization service based on TF-IDF sentence scoring."""

from __future__ import annotations

import logging
from typing import Literal

from sklearn.feature_extraction.text import TfidfVectorizer

from backend.app.services.preprocessing import clean_text, split_sentences, validate_text

logger = logging.getLogger(__name__)

SummaryLength = Literal["short", "medium", "long"]
SUMMARY_LENGTH_TO_SENTENCES: dict[SummaryLength, int] = {
    "short": 1,
    "medium": 3,
    "long": 5,
}


def summarize_text(
    text: str,
    max_sentences: int | None = None,
    summary_length: SummaryLength = "medium",
) -> list[str]:
    """Create an extractive summary from text using TF-IDF sentence ranking.

    The input text is cleaned, split into sentences, and each sentence is scored
    using a TF-IDF vectorizer. The highest-scoring sentences are returned in the
    order they originally appeared.
    """
    validate_text(text)

    if summary_length not in SUMMARY_LENGTH_TO_SENTENCES and summary_length is not None:
        valid = ", ".join(sorted(SUMMARY_LENGTH_TO_SENTENCES))
        raise ValueError(f"Unsupported summary length: {summary_length}. Choose one of: {valid}")

    if max_sentences is None:
        max_sentences = SUMMARY_LENGTH_TO_SENTENCES[summary_length]

    if not isinstance(max_sentences, int):
        logger.error("Invalid max_sentences value: %s", type(max_sentences).__name__)
        raise TypeError("max_sentences must be an integer")

    if max_sentences <= 0:
        logger.error("Invalid max_sentences value: %d", max_sentences)
        raise ValueError("max_sentences must be greater than zero")

    cleaned_text = clean_text(text)
    sentences = split_sentences(cleaned_text)

    if len(sentences) <= max_sentences:
        logger.debug("Returning all %d sentence(s)", len(sentences))
        return sentences

    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(sentences)

    sentence_scores = matrix.mean(axis=1).A1
    ranked_indices = sorted(range(len(sentences)), key=lambda index: sentence_scores[index], reverse=True)

    selected_indices = sorted(ranked_indices[:max_sentences])
    summary_sentences = [sentences[index] for index in selected_indices]

    logger.debug("Generated extractive summary with %d sentence(s)", len(summary_sentences))
    return summary_sentences
