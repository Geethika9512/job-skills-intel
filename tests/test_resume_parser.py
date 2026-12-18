
"""Tests for PDF resume text extraction."""

from io import BytesIO
from unittest.mock import MagicMock, patch

import pytest

from jsi.resume_parser import extract_resume_text


def test_extract_resume_text():
    mock_pdf = MagicMock()
    mock_page = MagicMock()
    mock_page.extract_text.return_value = "Python SQL Excel"

    mock_pdf.pages = [mock_page]

    with patch("jsi.resume_parser.pdfplumber.open") as mock_open:
        mock_open.return_value.__enter__.return_value = mock_pdf

        result = extract_resume_text(BytesIO(b"fake pdf"))

    assert result == "Python SQL Excel"


def test_empty_pdf_raises_error():
    mock_pdf = MagicMock()
    mock_page = MagicMock()
    mock_page.extract_text.return_value = None

    mock_pdf.pages = [mock_page]

    with patch("jsi.resume_parser.pdfplumber.open") as mock_open:
        mock_open.return_value.__enter__.return_value = mock_pdf

        with pytest.raises(ValueError, match="No readable text found"):
            extract_resume_text(BytesIO(b"fake pdf"))
