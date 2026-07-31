from unittest.mock import Mock, patch

import pytest

from backend.app.services.tag_generator import TagGenerator


def test_tag_generator_loads_keybert_model_lazily_and_returns_keywords() -> None:
    mock_model = Mock()
    mock_model.return_value = [("cats", 0.9), ("dogs", 0.7)]

    with patch("backend.app.services.tag_generator.build_keybert_model", return_value=mock_model) as mocked_builder:
        generator = TagGenerator()

        keywords = generator.generate_tags("Cats and dogs are common pets.")

    assert keywords == [("cats", 0.9), ("dogs", 0.7)]
    mocked_builder.assert_called_once_with(model="distilbert-base-nli-mean-tokens")
    mock_model.assert_called_once()


def test_tag_generator_loads_yake_model_lazily_and_returns_keywords() -> None:
    mock_model = Mock()
    mock_model.return_value = [("cats", 0.8), ("pets", 0.6)]

    with patch("backend.app.services.tag_generator.build_yake_model", return_value=mock_model) as mocked_builder:
        generator = TagGenerator(backend="yake")

        keywords = generator.generate_tags("Cats and dogs are common pets.", top_n=2)

    assert keywords == [("cats", 0.8), ("pets", 0.6)]
    mocked_builder.assert_called_once_with()
    mock_model.assert_called_once()


def test_tag_generator_loads_rake_model_lazily_and_returns_keywords() -> None:
    mock_model = Mock()
    mock_model.extract_keywords_from_text.return_value = [("cats", 0.7), ("dogs", 0.5)]

    with patch("backend.app.services.tag_generator.build_rake_model", return_value=mock_model) as mocked_builder:
        generator = TagGenerator(backend="rake")

        keywords = generator.generate_tags("Cats and dogs are common pets.", top_n=2)

    assert keywords == [("cats", 0.7), ("dogs", 0.5)]
    mocked_builder.assert_called_once_with()
    mock_model.extract_keywords_from_text.assert_called_once()


def test_tag_generator_rejects_invalid_backend() -> None:
    with pytest.raises(ValueError):
        TagGenerator(backend="rauke")


def test_tag_generator_rejects_invalid_top_n() -> None:
    generator = TagGenerator()

    with pytest.raises(ValueError):
        generator.generate_tags("Some text", top_n=0)


def test_tag_generator_rejects_empty_text() -> None:
    generator = TagGenerator()

    with pytest.raises(ValueError):
        generator.generate_tags("   \n\t")
