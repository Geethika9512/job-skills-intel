
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.skills import SkillExtractor

extractor = SkillExtractor()

sample = """
We need a Data Analyst with Python, SQL, Excel,
Power BI, and machine learning knowledge.
Experience with PostgreSQL is preferred.
"""

skills = extractor.extract(sample)

print("========== SKILL EXTRACTION TEST ==========")
print("Input:", sample)
print("\nExtracted skills:")

for skill in skills:
    print("-", skill)

print("\nTotal skills found:", len(skills))
