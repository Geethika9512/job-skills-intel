
"""Run job market analytics."""

import sys
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.analytics import skills_by_dimension, top_skills

# Load datasets
jobs = pd.read_csv(
    BASE_DIR / "data" / "processed" / "jobs_cleaned.csv"
)

job_skills = pd.read_csv(
    BASE_DIR / "data" / "processed" / "job_skills.csv"
)

output_dir = BASE_DIR / "data" / "processed"

# 1. Top skills
print("\n========== TOP 15 SKILLS ==========")
top = top_skills(job_skills)
print(top.to_string(index=False))
top.to_csv(output_dir / "top_skills.csv", index=False)

# 2. Skills by role
print("\n========== SKILLS BY ROLE ==========")
role_data = skills_by_dimension(jobs, job_skills, "role")
print(role_data.head(20).to_string(index=False))
role_data.to_csv(output_dir / "skills_by_role.csv", index=False)

# 3. Skills by city
print("\n========== SKILLS BY CITY ==========")
city_data = skills_by_dimension(jobs, job_skills, "city")
print(city_data.head(20).to_string(index=False))
city_data.to_csv(output_dir / "skills_by_city.csv", index=False)

# 4. Monthly skill trends
print("\n========== MONTHLY SKILL TRENDS ==========")
month_data = skills_by_dimension(jobs, job_skills, "month")
print(month_data.head(20).to_string(index=False))
month_data.to_csv(output_dir / "monthly_skill_trends.csv", index=False)

print("\nAnalytics completed successfully!")
print("Analytics CSV files saved in:", output_dir)
