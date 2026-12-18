
"""Clean and standardise raw job postings."""

import hashlib
import re

import pandas as pd

CITY_MAP = {
    "bengaluru": "Bangalore", "bangalore": "Bangalore",
    "gurugram": "Gurgaon", "gurgaon": "Gurgaon",
    "mumbai": "Mumbai", "bombay": "Mumbai",
    "hyderabad": "Hyderabad", "secunderabad": "Hyderabad",
    "chennai": "Chennai", "madras": "Chennai",
    "pune": "Pune", "delhi": "Delhi",
    "new delhi": "Delhi", "noida": "Noida",
}

ROLE_RULES = [
    ("Data Scientist", r"data scien|machine learning|ml engineer"),
    ("Data Analyst", r"data analy|business analy|bi analy"),
    ("Data Engineer", r"data engineer|etl|big data"),
    ("Frontend Developer", r"front ?end|react|ui developer"),
    ("Backend Developer", r"back ?end|java developer|node"),
    ("DevOps Engineer", r"devops|sre|site reliability|cloud engineer"),
]

REQUIRED_COLS = [
    "job_id", "title", "company",
    "location", "description", "posted_date"
]


def normalise_city(raw: str) -> str:
    """'Bengaluru, Karnataka' -> 'Bangalore'."""
    if not isinstance(raw, str) or not raw.strip():
        return "Unknown"

    first = raw.split(",")[0].strip().lower()
    return CITY_MAP.get(first, "Other")


def map_role(title: str) -> str:
    """Map a job title to a standard role family."""
    t = (title or "").lower()

    for role, pattern in ROLE_RULES:
        if re.search(pattern, t):
            return role

    return "Other"


def clean_text(text: str) -> str:
    """Strip HTML tags and collapse whitespace."""
    text = re.sub(r"<[^>]+>", " ", str(text or ""))
    return re.sub(r"\s+", " ", text).strip()


def dedupe_key(row: pd.Series) -> str:
    """Same company + title + description = same posting."""
    raw = (
        f"{row['company']}|{row['title']}|"
        f"{row['description'][:300]}"
    ).lower()

    return hashlib.md5(raw.encode()).hexdigest()


def clean_postings(df: pd.DataFrame) -> pd.DataFrame:
    missing = set(REQUIRED_COLS) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    out = df[REQUIRED_COLS].copy()

    out["title"] = out["title"].fillna("").str.strip()
    out["description"] = out["description"].map(clean_text)

    out = out[out["description"].str.len() >= 50]

    out["city"] = out["location"].map(normalise_city)
    out["role"] = out["title"].map(map_role)

    out["posted_date"] = pd.to_datetime(
    out["posted_date"],
    format="mixed",
    errors="coerce",
    utc=True
    )

    out = out.dropna(subset=["posted_date"])

    out["month"] = out["posted_date"].dt.to_period("M").astype(str)

    out["dedupe_key"] = out.apply(dedupe_key, axis=1)

    out = out.drop_duplicates("dedupe_key")
    out = out.drop(columns="dedupe_key")

    return out.reset_index(drop=True)
