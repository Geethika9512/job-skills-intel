import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from jsi.clean import clean_postings

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_combined.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_cleaned.csv"

print("Loading combined dataset...")

df = pd.read_csv(INPUT_FILE)

print("Raw postings:", len(df))

print("\nCleaning dataset...")

cleaned = clean_postings(df)

cleaned.to_csv(OUTPUT_FILE, index=False)

print("\n========== CLEANING REPORT ==========")
print("Raw postings:", len(df))
print("Clean postings:", len(cleaned))
print("Removed postings:", len(df) - len(cleaned))
print("Columns:", cleaned.columns.tolist())

print("\nSaved to:", OUTPUT_FILE)
print("\nCleaning completed!")
