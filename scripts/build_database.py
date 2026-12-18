"""Build the DuckDB database from processed CSV files."""

import sys
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.analytics import load_to_duckdb

# Load processed datasets
jobs = pd.read_csv(
    BASE_DIR / "data" / "processed" / "jobs_cleaned.csv"
)

job_skills = pd.read_csv(
    BASE_DIR / "data" / "processed" / "job_skills.csv"
)

# Create database directory
db_path = BASE_DIR / "data" / "jsi.duckdb"

# Load data into DuckDB
con = load_to_duckdb(
    jobs,
    job_skills,
    str(db_path)
)

print("========== DUCKDB DATABASE ==========")
print("Database created successfully!")

print("\nTables:")
print(con.execute("SHOW TABLES").df())

print("\nJobs table rows:")
print(con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0])

print("\nJob skills table rows:")
print(con.execute("SELECT COUNT(*) FROM job_skills").fetchone()[0])

con.close()