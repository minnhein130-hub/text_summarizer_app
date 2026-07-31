from unittest.mock import patch

from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_generate_tags_endpoint_returns_tags() -> None:
    with patch("backend.app.api.routes.tags.TagGenerator") as mock_generator_cls:
        mock_generator = mock_generator_cls.return_value
        mock_generator.generate_tags.return_value = [("cats", 0.9), ("dogs", 0.8)]

        response = client.post(
            "/api/tags/generate",
            json={"text": "Cats and dogs are common pets.", "backend": "keybert", "top_n": 2},
        )

    assert response.status_code == 200
    assert response.json() == {"tags": [["cats", 0.9], ["dogs", 0.8]]}


def test_generate_tags_endpoint_rejects_invalid_backend() -> None:
    response = client.post(
        "/api/tags/generate",
        json={"text": "Some text", "backend": "rauke", "top_n": 2},
    )

    assert response.status_code == 422
