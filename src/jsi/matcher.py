
"""Score how well a resume fits a job description."""

from dataclasses import dataclass

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from jsi.skills import SkillExtractor

SKILL_WEIGHT = 0.7
TEXT_WEIGHT = 0.3


@dataclass
class MatchResult:
    score: float
    skill_coverage: float
    text_similarity: float
    matched: list[str]
    missing: list[str]


def text_similarity(a: str, b: str) -> float:
    vec = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        tfidf = vec.fit_transform([a or "", b or ""])
    except ValueError:
        return 0.0

    return float(
        cosine_similarity(tfidf[0], tfidf[1])[0, 0]
    )


def match(
    resume_text: str,
    jd_text: str,
    extractor: SkillExtractor
) -> MatchResult:

    jd_skills = set(extractor.extract(jd_text))
    cv_skills = set(extractor.extract(resume_text))

    matched = sorted(jd_skills & cv_skills)
    missing = sorted(jd_skills - cv_skills)

    coverage = (
        len(matched) / len(jd_skills)
        if jd_skills else 0.0
    )

    sim = text_similarity(resume_text, jd_text)

    score = 100 * (
        SKILL_WEIGHT * coverage +
        TEXT_WEIGHT * sim
    )

    return MatchResult(
        round(score, 1),
        round(100 * coverage, 1),
        round(100 * sim, 1),
        matched,
        missing
    )
