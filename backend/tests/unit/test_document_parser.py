from pathlib import Path
from unittest.mock import Mock, mock_open, patch

import pytest

from backend.app.services.document_parser import DocumentParser


def test_parses_txt_files() -> None:
    parser = DocumentParser()
    file_path = Path("sample.txt")

    with patch("pathlib.Path.open", mock_open(read_data="Plain text content")) as mocked_open:
        result = parser.parse(file_path)

    assert result == "Plain text content"
    mocked_open.assert_called_once_with("r", encoding="utf-8")


def test_parses_docx_files() -> None:
    parser = DocumentParser()
    file_path = Path("sample.docx")

    mock_doc = Mock()
    mock_doc.paragraphs = [Mock(text="Paragraph one"), Mock(text="Paragraph two")]

    with patch("backend.app.services.document_parser.docx_document", return_value=mock_doc) as mocked_document:
        result = parser.parse(file_path)

    assert result == "Paragraph one\nParagraph two"
    mocked_document.assert_called_once_with(file_path)


def test_parses_pdf_files() -> None:
    parser = DocumentParser()
    file_path = Path("sample.pdf")

    mock_reader = Mock()
    mock_reader.pages = [Mock(extract_text=Mock(return_value="Page one")), Mock(extract_text=Mock(return_value="Page two"))]

    with patch("backend.app.services.document_parser.PdfReader", return_value=mock_reader) as mocked_reader:
        result = parser.parse(file_path)

    assert result == "Page one\nPage two"
    mocked_reader.assert_called_once_with(file_path)


def test_rejects_unsupported_file_type() -> None:
    parser = DocumentParser()

    with pytest.raises(ValueError):
        parser.parse(Path("sample.md"))
