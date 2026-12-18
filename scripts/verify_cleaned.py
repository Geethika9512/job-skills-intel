
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
FILE = BASE_DIR / "data" / "processed" / "jobs_cleaned.csv"

df = pd.read_csv(FILE)

print("========== CLEANED DATA VERIFICATION ==========")

print("Total rows:", len(df))
print("\nColumns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nRole-wise count:")
print(df["role"].value_counts())

print("\nCity-wise count:")
print(df["city"].value_counts().head(10))

print("\nVerification completed!")
