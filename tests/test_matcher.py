
"""Tests for the resume matching engine."""

from jsi.matcher import match
from jsi.skills import SkillExtractor


def test_perfect_skill_match():
    extractor = SkillExtractor()

    resume = "Python SQL Excel Power BI"
    job_description = "Python SQL Excel Power BI"

    result = match(resume, job_description, extractor)

    assert result.skill_coverage == 100.0
    assert result.matched == ["excel", "power bi", "python", "sql"]
    assert result.missing == []


def test_missing_skills():
    extractor = SkillExtractor()

    resume = "Python SQL"
    job_description = "Python SQL Excel"

    result = match(resume, job_description, extractor)

    assert result.skill_coverage < 100.0
    assert "excel" in result.missing
    assert "python" in result.matched
    assert "sql" in result.matched


def test_empty_job_description():
    extractor = SkillExtractor()

    result = match("Python SQL", "", extractor)

    assert result.skill_coverage == 0.0
    assert result.matched == []
    assert result.missing == []
    assert result.score == 0.0
