"""Test DuckDB analytics functions."""

import sys
from pathlib import Path

import duckdb

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.analytics import co_occurrence, monthly_trend, top_skills

db_path = BASE_DIR / "data" / "jsi.duckdb"
con = duckdb.connect(str(db_path), read_only=True)

# 1. Overall top skills
print("\n========== TOP 10 SKILLS ==========")
print(top_skills(con, n=10).to_string(index=False))

# 2. Skills for Data Analyst
print("\n========== DATA ANALYST SKILLS ==========")
print(top_skills(con, role="Data Analyst", n=10).to_string(index=False))

# 3. Monthly trends
print("\n========== MONTHLY SKILL TRENDS ==========")
print(
    monthly_trend(
        con,
        ["python", "sql", "excel", "power bi"]
    ).head(15).to_string(index=False)
)

# 4. Skill co-occurrence
print("\n========== SKILL CO-OCCURRENCE ==========")
print(co_occurrence(con, min_count=10).head(15).to_string(index=False))

con.close()