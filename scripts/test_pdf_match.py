
"""Test resume matching using an extracted PDF resume."""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.matcher import match
from jsi.resume_parser import extract_resume_text
from jsi.skills import SkillExtractor

# 1. Load the synthetic PDF resume
pdf_path = BASE_DIR / "data" / "raw" / "sample_resume.pdf"

# 2. Sample job description
jd_text = """
We are looking for a Data Analyst.

Required skills:
Python, SQL, Excel, Power BI and Tableau.

The candidate should have experience in:
Data cleaning, data analysis, dashboard development,
reporting and data visualization.
"""

try:
    # 3. Extract text from PDF
    resume_text = extract_resume_text(pdf_path)

    # 4. Initialize skill extractor
    extractor = SkillExtractor()

    # 5. Calculate resume match
    result = match(resume_text, jd_text, extractor)

    # 6. Display results
    print("========== PDF RESUME MATCHING RESULTS ==========")

    print(f"Overall Match Score: {result.score}%")
    print(f"Skill Coverage: {result.skill_coverage}%")
    print(f"Text Similarity: {result.text_similarity}%")

    print("\nMatched Skills:")
    for skill in result.matched:
        print("-", skill)

    print("\nMissing Skills:")
    for skill in result.missing:
        print("-", skill)

except FileNotFoundError:
    print("Sample PDF not found. Check data/raw/sample_resume.pdf")

except ValueError as error:
    print("Resume extraction error:", error)
