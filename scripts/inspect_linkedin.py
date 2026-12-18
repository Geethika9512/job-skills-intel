
from pathlib import Path

import pandas as pd

# Get the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Find CSV files inside data/raw
raw_folder = BASE_DIR / "data" / "raw"

print("Checking raw folder:", raw_folder)

print("\nAvailable files:")
for file in raw_folder.iterdir():
    print(file.name)

# Select LinkedIn CSV
file_path = raw_folder / "postings.csv"

print("\nChecking LinkedIn dataset...")

df = pd.read_csv(file_path, nrows=5)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())
