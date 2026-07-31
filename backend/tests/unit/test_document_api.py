from unittest.mock import patch

from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_parse_document_endpoint_returns_filename_and_content() -> None:
    with patch("backend.app.api.routes.document.DocumentParser") as mock_parser_cls:
        mock_parser = mock_parser_cls.return_value
        mock_parser.parse.return_value = "Parsed content"

        response = client.post(
            "/api/document/parse",
            files={"file": ("sample.txt", b"plain text", "text/plain")},
        )

    assert response.status_code == 200
    assert response.json() == {"filename": "sample.txt", "content": "Parsed content"}


def test_parse_document_endpoint_rejects_unsupported_file_type() -> None:
    response = client.post(
        "/api/document/parse",
        files={"file": ("sample.md", b"not supported", "text/markdown")},
    )

    assert response.status_code == 422
