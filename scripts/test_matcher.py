
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.matcher import match
from jsi.skills import SkillExtractor

extractor = SkillExtractor()

resume = """
I have experience in Python, SQL, Excel and Power BI.
I have worked on data analysis and visualization projects.
"""

job_description = """
We are looking for a Data Analyst with Python, SQL,
Excel, Power BI and Tableau skills.
The candidate should have experience in data analysis
and dashboard development.
"""

result = match(resume, job_description, extractor)

print("========== RESUME MATCHING RESULTS ==========")
print("Overall Match Score:", result.score, "%")
print("Skill Coverage:", result.skill_coverage, "%")
print("Text Similarity:", result.text_similarity, "%")

print("\nMatched Skills:")
for skill in result.matched:
    print("-", skill)

print("\nMissing Skills:")
for skill in result.missing:
    print("-", skill)
