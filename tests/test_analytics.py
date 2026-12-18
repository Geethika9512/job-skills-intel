
"""Tests for DuckDB analytics functions."""

import duckdb
import pandas as pd

from jsi.analytics import (
    co_occurrence,
    load_to_duckdb,
    monthly_trend,
    top_skills,
)


def create_test_database():
    jobs = pd.DataFrame({
        "job_id": [1, 2, 3, 4],
        "role": [
            "Data Analyst",
            "Data Analyst",
            "Data Scientist",
            "Developer",
        ],
        "city": [
            "Hyderabad",
            "Bangalore",
            "Hyderabad",
            "Mumbai",
        ],
        "month": [
            "2024-01",
            "2024-01",
            "2024-02",
            "2024-02",
        ],
    })

    job_skills = pd.DataFrame({
        "job_id": [1, 1, 2, 2, 3, 3, 4],
        "skill": [
            "python", "sql",
            "python", "excel",
            "python", "machine learning",
            "java",
        ],
        "category": [
            "Programming", "Data",
            "Programming", "BI",
            "Programming", "AI/ML",
            "Programming",
        ],
    })

    con = duckdb.connect(":memory:")
    con.register("jobs_df", jobs)
    con.register("skills_df", job_skills)

    con.execute("CREATE TABLE jobs AS SELECT * FROM jobs_df")
    con.execute("CREATE TABLE job_skills AS SELECT * FROM skills_df")

    return con


def test_top_skills():
    con = create_test_database()

    result = top_skills(con, n=3)

    assert not result.empty
    assert result.iloc[0]["skill"] == "python"
    assert result.iloc[0]["postings"] == 3

    con.close()


def test_top_skills_with_filters():
    con = create_test_database()

    result = top_skills(
        con,
        role="Data Analyst",
        city="Hyderabad",
        n=5,
    )

    assert len(result) == 2
    assert set(result["skill"]) == {"python", "sql"}

    con.close()


def test_monthly_trend():
    con = create_test_database()

    result = monthly_trend(con, ["python"])

    assert not result.empty
    assert "month" in result.columns
    assert "skill" in result.columns
    assert "pct" in result.columns

    con.close()


def test_monthly_trend_empty_skills():
    con = create_test_database()

    result = monthly_trend(con, [])

    assert result.empty
    assert list(result.columns) == ["month", "skill", "pct"]

    con.close()


def test_co_occurrence():
    con = create_test_database()

    result = co_occurrence(con, min_count=1)

    assert not result.empty

    pair = result[
        (result["skill_a"] == "python")
        & (result["skill_b"] == "sql")
    ]

    assert len(pair) == 1
    assert pair.iloc[0]["together"] == 1

    con.close()


def test_load_to_duckdb(tmp_path):
    jobs = pd.DataFrame({
        "job_id": [1],
        "role": ["Data Analyst"],
    })

    skills = pd.DataFrame({
        "job_id": [1],
        "skill": ["python"],
        "category": ["Programming"],
    })

    db_path = str(tmp_path / "test.duckdb")

    con = load_to_duckdb(jobs, skills, db_path)

    assert con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 1
    assert con.execute("SELECT COUNT(*) FROM job_skills").fetchone()[0] == 1

    con.close()
