from unittest.mock import Mock, patch

from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


@patch("backend.app.api.routes.document_processor.DocumentProcessor")
def test_process_document_endpoint_returns_summary_and_tags(mock_processor_cls: Mock) -> None:
    mock_processor = mock_processor_cls.return_value
    mock_processor.process_document.return_value = Mock(
        extracted_text="Parsed content",
        summary="Summary",
        generated_tags={"keybert": [("keyword", 0.91)]},
    )

    response = client.post(
        "/api/process-document",
        files={"file": ("sample.txt", b"plain text", "text/plain")},
        data={"summarizer_type": "extractive", "tagger_type": "keybert"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "filename": "sample.txt",
        "text": "Parsed content",
        "summary": "Summary",
        "tags": [{"keyword": "keyword", "score": 0.91}],
    }


def test_process_document_endpoint_rejects_unsupported_extension() -> None:
    response = client.post(
        "/api/process-document",
        files={"file": ("sample.md", b"unsupported", "text/markdown")},
        data={"summarizer_type": "extractive", "tagger_type": "keybert"},
    )

    assert response.status_code == 422


def test_process_document_endpoint_rejects_empty_file() -> None:
    response = client.post(
        "/api/process-document",
        files={"file": ("sample.txt", b"", "text/plain")},
        data={"summarizer_type": "extractive", "tagger_type": "keybert"},
    )

    assert response.status_code == 422


def test_process_document_endpoint_rejects_invalid_summarizer() -> None:
    response = client.post(
        "/api/process-document",
        files={"file": ("sample.txt", b"plain text", "text/plain")},
        data={"summarizer_type": "unknown", "tagger_type": "keybert"},
    )

    assert response.status_code == 422


def test_process_document_endpoint_rejects_invalid_tagger() -> None:
    response = client.post(
        "/api/process-document",
        files={"file": ("sample.txt", b"plain text", "text/plain")},
        data={"summarizer_type": "extractive", "tagger_type": "unknown"},
    )

    assert response.status_code == 422


@patch("backend.app.api.routes.document_processor.DocumentProcessor")
def test_process_document_endpoint_handles_processor_exception(mock_processor_cls: Mock) -> None:
    mock_processor = mock_processor_cls.return_value
    mock_processor.process_document.side_effect = RuntimeError("boom")

    response = client.post(
        "/api/process-document",
        files={"file": ("sample.txt", b"plain text", "text/plain")},
        data={"summarizer_type": "extractive", "tagger_type": "keybert"},
    )

    assert response.status_code == 500
