from unittest.mock import Mock, patch

import pytest

from backend.app.services.tag_generator import TagGenerator


def test_tag_generator_loads_model_lazily_and_returns_keywords() -> None:
    mock_model = Mock()
    mock_model.return_value = [("cats", 0.9), ("dogs", 0.7)]

    with patch("backend.app.services.tag_generator.build_keybert_model", return_value=mock_model) as mocked_builder:
        generator = TagGenerator()

        keywords = generator.generate_tags("Cats and dogs are common pets.")

    assert keywords == [("cats", 0.9), ("dogs", 0.7)]
    mocked_builder.assert_called_once_with(model="distilbert-base-nli-mean-tokens")
    mock_model.assert_called_once()


def test_tag_generator_rejects_invalid_top_n() -> None:
    generator = TagGenerator()

    with pytest.raises(ValueError):
        generator.generate_tags("Some text", top_n=0)


def test_tag_generator_rejects_empty_text() -> None:
    generator = TagGenerator()

    with pytest.raises(ValueError):
        generator.generate_tags("   \n\t")
