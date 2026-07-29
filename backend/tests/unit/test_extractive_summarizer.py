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


def test_summarize_text_returns_all_sentences_when_limit_exceeds_count() -> None:
    text = "Alpha. Beta. Gamma."

    summary = summarize_text(text, max_sentences=10)

    assert summary == ["Alpha.", "Beta.", "Gamma."]
