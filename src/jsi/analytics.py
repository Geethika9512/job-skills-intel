
"""Analytics functions for job market skill demand."""

import duckdb
import pandas as pd


def load_to_duckdb(
    jobs: pd.DataFrame,
    job_skills: pd.DataFrame,
    db_path: str = "data/jsi.duckdb"
):
    """Load jobs and job skills into DuckDB."""

    con = duckdb.connect(db_path)

    con.execute(
        "CREATE OR REPLACE TABLE jobs AS SELECT * FROM jobs"
    )

    con.execute(
        "CREATE OR REPLACE TABLE job_skills AS SELECT * FROM job_skills"
    )

    return con


def top_skills(
    con,
    role: str | None = None,
    city: str | None = None,
    n: int = 10
) -> pd.DataFrame:
    """Get top skills, optionally filtered by role and city."""

    sql = """
        WITH base AS (
            SELECT job_id
            FROM jobs
            WHERE ($role IS NULL OR role = $role)
              AND ($city IS NULL OR city = $city)
        )
        SELECT
            s.skill,
            s.category,
            COUNT(DISTINCT s.job_id) AS postings,
            ROUND(
                100.0 * COUNT(DISTINCT s.job_id)
                / (SELECT COUNT(*) FROM base), 1
            ) AS pct_of_postings
        FROM job_skills s
        JOIN base b USING (job_id)
        GROUP BY s.skill, s.category
        ORDER BY postings DESC, s.skill
        LIMIT $n
    """

    return con.execute(
        sql,
        {"role": role, "city": city, "n": n}
    ).df()


def monthly_trend(con, skills: list[str]) -> pd.DataFrame:
    """Get month-wise percentage of postings mentioning each skill."""

    if not skills:
        return pd.DataFrame(columns=["month", "skill", "pct"])

    sql = """
        SELECT
            j.month,
            s.skill,
            ROUND(
                100.0 * COUNT(DISTINCT s.job_id)
                / ANY_VALUE(t.total), 1
            ) AS pct
        FROM job_skills s
        JOIN jobs j USING (job_id)
        JOIN (
            SELECT month, COUNT(*) AS total
            FROM jobs
            GROUP BY month
        ) t USING (month)
        WHERE s.skill IN (SELECT UNNEST($skills))
        GROUP BY j.month, s.skill
        ORDER BY j.month, s.skill
    """

    return con.execute(sql, {"skills": skills}).df()


def co_occurrence(con, min_count: int = 2) -> pd.DataFrame:
    """Find skill pairs appearing together in job postings."""

    sql = """
        SELECT
            a.skill AS skill_a,
            b.skill AS skill_b,
            COUNT(*) AS together
        FROM job_skills a
        JOIN job_skills b
            ON a.job_id = b.job_id
            AND a.skill < b.skill
        GROUP BY 1, 2
        HAVING COUNT(*) >= $m
        ORDER BY together DESC
    """

    return con.execute(sql, {"m": min_count}).df()
