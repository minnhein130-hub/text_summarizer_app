from unittest.mock import Mock, patch

import pytest

from backend.app.services.abstractive_summarizer import AbstractiveSummarizer


def test_summarizer_loads_model_lazily_and_generates_summary() -> None:
    mock_pipeline = Mock()
    mock_pipeline.return_value = [{"summary_text": "A concise summary."}]

    with patch("backend.app.services.abstractive_summarizer.build_pipeline", return_value=mock_pipeline) as mocked_pipeline:
        summarizer = AbstractiveSummarizer()

        summary = summarizer.summarize("This is a long article about cats and dogs.")

    assert summary == "A concise summary."
    mocked_pipeline.assert_called_once_with(
        "summarization",
        model="facebook/bart-large-cnn",
        device=None,
    )
    mock_pipeline.assert_called_once()


def test_summarizer_rejects_unsupported_model_name() -> None:
    with pytest.raises(ValueError):
        AbstractiveSummarizer(model_name="facebook/pegasus-large")


def test_summarizer_rejects_empty_text() -> None:
    summarizer = AbstractiveSummarizer()

    with pytest.raises(ValueError):
        summarizer.summarize("   \n\t")
