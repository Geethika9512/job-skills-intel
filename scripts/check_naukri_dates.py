
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "naukri_com-job_sample.csv"
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "naukri_normalized.csv"

print("Checking original Naukri dates...")

raw = pd.read_csv(RAW_FILE)

print("\nOriginal postdate values:")
print(raw["postdate"].head(15).to_string(index=False))

print("\nOriginal date data type:")
print(raw["postdate"].dtype)

print("\nOriginal missing dates:")
print(raw["postdate"].isna().sum())

print("\nChecking normalized dates...")

processed = pd.read_csv(PROCESSED_FILE)

print("\nNormalized posted_date values:")
print(processed["posted_date"].head(15).to_string(index=False))

print("\nNormalized missing dates:")
print(processed["posted_date"].isna().sum())

print("\nNaukri date investigation completed!")
