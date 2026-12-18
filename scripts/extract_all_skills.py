
"""Extract skills from all cleaned job postings."""

import sys
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.skills import SkillExtractor

# Load cleaned job postings
input_file = BASE_DIR / "data" / "processed" / "jobs_cleaned.csv"
output_file = BASE_DIR / "data" / "processed" / "job_skills.csv"

print("Loading cleaned job postings...")
jobs = pd.read_csv(input_file)

print("Total jobs:", len(jobs))

# Initialize skill extractor
print("\nInitializing skill extractor...")
extractor = SkillExtractor()

# Extract skills from all job descriptions
print("\nExtracting skills from job descriptions...")
job_skills = extractor.explode(jobs)

# Save extracted skills
job_skills.to_csv(output_file, index=False)

print("\n========== SKILL EXTRACTION SUMMARY ==========")
print("Total jobs:", len(jobs))
print("Total job-skill records:", len(job_skills))
print("Unique skills:", job_skills["skill"].nunique())
print("Unique categories:", job_skills["category"].nunique())

print("\nTop 15 skills:")
print(job_skills["skill"].value_counts().head(15))

print("\nSaved to:", output_file)
