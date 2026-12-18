"""End-to-end pipeline: raw CSV -> clean -> skills -> DuckDB.

Usage:  python -m jsi.pipeline data/raw/postings.csv
"""
import sys
import time

import pandas as pd

from jsi.analytics import load_to_duckdb, top_skills
from jsi.clean import clean_postings
from jsi.skills import SkillExtractor


def run(raw_path: str, db_path: str = "data/jsi.duckdb") -> None:
    t0 = time.time()
    raw = pd.read_csv(raw_path)
    jobs = clean_postings(raw)
    print(f"[clean]   {len(raw):>6} raw -> {len(jobs):>6} clean postings")

    job_skills = SkillExtractor().explode(jobs)
    print(f"[skills]  {len(job_skills):>6} job-skill rows, {job_skills.skill.nunique()} distinct skills")

    jobs.to_parquet("data/processed/jobs.parquet", index=False)
    job_skills.to_parquet("data/processed/job_skills.parquet", index=False)
    con = load_to_duckdb(jobs, job_skills, db_path)
    print(f"[load]    DuckDB written to {db_path}")
    print("\nTop 5 skills overall:\n", top_skills(con, n=5).to_string(index=False))
    print(f"\nDone in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "data/raw/postings.csv")
