
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

FILE = BASE_DIR / "data" / "processed" / "jobs_combined.csv"

df = pd.read_csv(FILE)

dates = pd.to_datetime(
    df["posted_date"],
    format="mixed",
    errors="coerce",
    utc=True
)

print("Total postings:", len(df))
print("Valid dates:", dates.notna().sum())
print("Missing/invalid dates:", dates.isna().sum())

print("\nEarliest date:", dates.min())
print("Latest date:", dates.max())

print("\nDate verification completed!")
