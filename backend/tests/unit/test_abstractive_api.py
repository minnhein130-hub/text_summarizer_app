from unittest.mock import patch

from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_abstractive_summarize_endpoint_returns_summary() -> None:
    with patch("backend.app.api.routes.abstractive.AbstractiveSummarizer") as mock_summarizer_cls:
        mock_summarizer = mock_summarizer_cls.return_value
        mock_summarizer.summarize.return_value = "A concise summary"

        response = client.post(
            "/api/summarize/abstractive",
            json={"text": "A long article about cats and dogs."},
        )

    assert response.status_code == 200
    assert response.json() == {"summary": "A concise summary"}


def test_abstractive_summarize_endpoint_accepts_summary_length() -> None:
    with patch("backend.app.api.routes.abstractive.AbstractiveSummarizer") as mock_summarizer_cls:
        mock_summarizer = mock_summarizer_cls.return_value
        mock_summarizer.summarize.return_value = "A short summary"

        response = client.post(
            "/api/summarize/abstractive",
            json={"text": "A long article about cats and dogs.", "summary_length": "short"},
        )

    assert response.status_code == 200
    assert response.json() == {"summary": "A short summary"}
    mock_summarizer.summarize.assert_called_once_with("A long article about cats and dogs.", "short")


def test_abstractive_summarize_endpoint_rejects_invalid_length() -> None:
    response = client.post(
        "/api/summarize/abstractive",
        json={"text": "A long article about cats and dogs.", "summary_length": "tiny"},
    )

    assert response.status_code == 422


def test_abstractive_summarize_endpoint_handles_empty_text() -> None:
    response = client.post(
        "/api/summarize/abstractive",
        json={"text": "   \n\t"},
    )

    assert response.status_code == 422
