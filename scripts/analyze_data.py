
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_combined.csv"


def main():

    print("Loading combined dataset...")

    df = pd.read_csv(INPUT_FILE, low_memory=False)

    print("\n========== DATASET OVERVIEW ==========")
    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))
    print("\nColumns:")
    print(df.columns.tolist())

    # Source-wise records
    print("\n========== SOURCE-WISE COUNT ==========")
    print(df["source"].value_counts(dropna=False))

    # Missing values
    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    # Empty text values
    print("\n========== EMPTY VALUES ==========")

    for col in ["job_id", "title", "company", "location", "description"]:
        empty_count = (
            df[col].fillna("").astype(str).str.strip().eq("").sum()
        )
        print(f"{col}: {empty_count}")

    # Duplicate analysis
    print("\n========== DUPLICATES ==========")

    print("Exact duplicate rows:", df.duplicated().sum())

    print(
        "Duplicate source + job ID:",
        df.duplicated(subset=["source", "job_id"]).sum()
    )

    # Date analysis
    dates = pd.to_datetime(
        df["posted_date"],
        errors="coerce",
        utc=True
    )

    print("\n========== DATE ANALYSIS ==========")
    print("Invalid or missing dates:", dates.isna().sum())
    print("Earliest date:", dates.min())
    print("Latest date:", dates.max())

    print("\nData quality analysis completed!")


if __name__ == "__main__":
    main()
