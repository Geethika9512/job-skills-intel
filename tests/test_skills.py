
"""Tests for the skill extraction engine."""

from jsi.skills import SkillExtractor


def test_extract_python_and_sql():
    extractor = SkillExtractor()

    text = "I have experience in Python and SQL."

    result = extractor.extract(text)

    assert "python" in result
    assert "sql" in result


def test_extract_aliases():
    extractor = SkillExtractor()

    text = "I have worked with PowerBI and PySpark."

    result = extractor.extract(text)

    assert "power bi" in result
    assert "spark" in result


def test_empty_text():
    extractor = SkillExtractor()

    result = extractor.extract("")

    assert result == []
