from unittest.mock import Mock, patch

import pytest

from backend.app.services.tag_generator import TagGenerator


def test_tag_generator_loads_keybert_model_lazily_and_returns_keywords():
    mock_model = Mock()
    mock_model.extract_keywords.return_value = [
        ("cats", 0.9),
        ("dogs", 0.7),
    ]

    with patch(
        "backend.app.services.tag_generator.build_keybert_model",
        return_value=mock_model,
    ) as mocked_builder:

        generator = TagGenerator()

        keywords = generator.generate_tags(
            "Cats and dogs are common pets."
        )

        mocked_builder.assert_called_once()
        mock_model.extract_keywords.assert_called_once()

        assert keywords == [
            ("cats", 0.9),
            ("dogs", 0.7),
        ]


def test_tag_generator_loads_yake_model_lazily_and_returns_keywords():
    mock_model = Mock()
    mock_model.extract_keywords.return_value = [
        ("cats", 0.8),
        ("pets", 0.6),
    ]

    with patch(
        "backend.app.services.tag_generator.build_yake_model",
        return_value=mock_model,
    ) as mocked_builder:

        generator = TagGenerator(backend="yake")

        keywords = generator.generate_tags(
            "Cats and dogs are common pets.",
            top_n=2,
        )

        mocked_builder.assert_called_once()
        mock_model.extract_keywords.assert_called_once()

        assert keywords == [
            ("cats", 0.8),
            ("pets", 0.6),
        ]


def test_tag_generator_loads_rake_model_lazily_and_returns_keywords():
    mock_model = Mock()

    mock_model.get_ranked_phrases_with_scores.return_value = [
        (4.5, "cats"),
        (3.2, "dogs"),
    ]

    with patch(
        "backend.app.services.tag_generator.build_rake_model",
        return_value=mock_model,
    ) as mocked_builder:

        generator = TagGenerator(backend="rake")

        keywords = generator.generate_tags(
            "Cats and dogs are common pets.",
            top_n=2,
        )

        mocked_builder.assert_called_once()
        mock_model.extract_keywords_from_text.assert_called_once()
        mock_model.get_ranked_phrases_with_scores.assert_called_once()

        assert keywords == [
            ("cats", 4.5),
            ("dogs", 3.2),
        ]


def test_invalid_backend():
    with pytest.raises(ValueError):
        TagGenerator(backend="invalid")