import pytest

from backend.app.services.preprocessing import (
    clean_text,
    split_sentences,
    validate_text,
    word_count,
)


def test_clean_text_normalizes_whitespace_and_punctuation() -> None:
    text = "  Hello,   world!\n\nThis is  a test.  "

    assert clean_text(text) == "Hello, world! This is a test."


def test_split_sentences_returns_sentence_list() -> None:
    text = "First sentence. Second sentence! Third sentence?"

    assert split_sentences(text) == [
        "First sentence.",
        "Second sentence!",
        "Third sentence?",
    ]


def test_word_count_counts_words_in_text() -> None:
    text = "Hello, world! This is a test."

    assert word_count(text) == 6


def test_validate_text_raises_for_empty_or_non_string_input() -> None:
    with pytest.raises(ValueError):
        validate_text("   \n\t")

    with pytest.raises(TypeError):
        validate_text(None)  # type: ignore[arg-type]
