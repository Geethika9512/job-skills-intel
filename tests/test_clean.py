
"""Tests for job posting data cleaning."""

import pandas as pd
import pytest

from jsi.clean import (
    clean_postings,
    clean_text,
    dedupe_key,
    map_role,
    normalise_city,
)


def test_normalise_city():
    assert normalise_city("Bengaluru, Karnataka") == "Bangalore"
    assert normalise_city("Bombay, Maharashtra") == "Mumbai"
    assert normalise_city("Hyderabad") == "Hyderabad"
    assert normalise_city("") == "Unknown"
    assert normalise_city("Unknown City") == "Other"


def test_map_role():
    assert map_role("Senior Data Analyst") == "Data Analyst"
    assert map_role("Python Data Scientist") == "Data Scientist"
    assert map_role("Frontend React Developer") == "Frontend Developer"
    assert map_role("Unknown Position") == "Other"


def test_clean_text():
    result = clean_text("<p>Python   SQL</p>  Developer")
    assert result == "Python SQL Developer"


def test_dedupe_key():
    row = pd.Series({
        "company": "ABC",
        "title": "Data Analyst",
        "description": "Python SQL developer"
    })

    key1 = dedupe_key(row)
    key2 = dedupe_key(row)

    assert key1 == key2


def test_clean_postings():
    data = pd.DataFrame({
        "job_id": [1, 2, 3],
        "title": ["Data Analyst", "Data Scientist", "Developer"],
        "company": ["ABC", "XYZ", "PQR"],
        "location": [
            "Hyderabad",
            "Bengaluru",
            "Mumbai"
        ],
        "description": [
            "Python SQL Excel Power BI " * 5,
            "Machine learning Python SQL " * 5,
            "Short description"
        ],
        "posted_date": [
            "2024-01-10",
            "2024-02-15",
            "2024-03-20"
        ]
    })

    result = clean_postings(data)

    assert len(result) == 2
    assert "city" in result.columns
    assert "role" in result.columns
    assert "month" in result.columns
    assert result.iloc[0]["city"] == "Hyderabad"
    assert result.iloc[0]["role"] == "Data Analyst"


def test_missing_required_columns():
    data = pd.DataFrame({
        "job_id": [1],
        "title": ["Data Analyst"]
    })

    with pytest.raises(ValueError, match="Missing columns"):
        clean_postings(data)
