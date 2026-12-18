
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

file_path = (
    BASE_DIR
    / "data"
    / "raw"
    / "naukri_com-job_sample.csv"
)

print("Checking Naukri dataset...")

df = pd.read_csv(file_path, nrows=5)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nRows and columns loaded:")
print(df.shape)
