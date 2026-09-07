from backend.app.services.extractive_summarizer import summarize_text


def test_summarize_text_returns_top_ranked_sentences_in_order() -> None:
    text = (
        "Cats are small pets. Dogs are loyal companions. "
        "Cats and dogs both need care. Dogs often play fetch. "
        "Cats enjoy sleeping."
    )

    summary = summarize_text(text, max_sentences=2)

    assert len(summary) == 2
    assert summary[0] in [
        "Cats are small pets.",
        "Dogs are loyal companions.",
        "Cats and dogs both need care.",
        "Dogs often play fetch.",
        "Cats enjoy sleeping.",
    ]
    assert summary[1] in [
        "Cats are small pets.",
        "Dogs are loyal companions.",
        "Cats and dogs both need care.",
        "Dogs often play fetch.",
        "Cats enjoy sleeping.",
    ]
    assert summary == sorted(summary, key=lambda sentence: text.index(sentence))


def test_summarize_text_respects_summary_length() -> None:
    text = "Alpha. Beta. Gamma. Delta. Epsilon."

    short_summary = summarize_text(text, summary_length="short")
    medium_summary = summarize_text(text, summary_length="medium")
    long_summary = summarize_text(text, summary_length="long")

    assert len(short_summary) == 1
    assert len(medium_summary) == 3
    assert len(long_summary) == 5


def test_summarize_text_returns_all_sentences_when_limit_exceeds_count() -> None:
    text = "Alpha. Beta. Gamma."

    summary = summarize_text(text, max_sentences=10)

    assert summary == ["Alpha.", "Beta.", "Gamma."]
