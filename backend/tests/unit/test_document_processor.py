from unittest.mock import Mock, patch

import pytest

from backend.app.services.document_processor import DocumentProcessor, DocumentProcessingResult


@patch("backend.app.services.document_processor.TagGenerator")
@patch("backend.app.services.document_processor.AbstractiveSummarizer")
@patch("backend.app.services.document_processor.DocumentParser")
def test_process_document_returns_extracted_text_summary_and_tags(
    mock_parser_cls: Mock,
    mock_abstractive_cls: Mock,
    mock_tag_cls: Mock,
) -> None:
    mock_parser = mock_parser_cls.return_value
    mock_parser.parse.return_value = "Parsed text"
    mock_abstractive = mock_abstractive_cls.return_value
    mock_abstractive.summarize.return_value = "Abstractive summary"
    mock_tag = mock_tag_cls.return_value
    mock_tag.generate_tags.return_value = [("keyword", 0.9)]

    processor = DocumentProcessor()
    result = processor.process_document("sample.pdf", summary_method="abstractive", tag_backends=["keybert"])

    assert isinstance(result, DocumentProcessingResult)
    assert result.extracted_text == "Parsed text"
    assert result.summary == "Abstractive summary"
    assert result.generated_tags == {"keybert": [("keyword", 0.9)]}
    mock_parser_cls.assert_called_once_with()
    mock_abstractive_cls.assert_called_once_with()
    mock_tag_cls.assert_called_once_with(backend="keybert")


def test_process_document_rejects_unsupported_summary_method() -> None:
    processor = DocumentProcessor()

    with pytest.raises(ValueError, match="Unsupported summary method"):
        processor.process_document("sample.pdf", summary_method="unknown")
