
from pathlib import Path

import pandas as pd

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "raw" / "postings.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "linkedin_normalized.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Map LinkedIn columns to the JSI standard columns
COLUMN_MAPPING = {
    "job_id": "job_id",
    "title": "title",
    "company_name": "company",
    "location": "location",
    "description": "description",
}

def convert_posted_date(df):
    # Prefer listed_time; use original_listed_time if needed
    date_values = df["listed_time"].fillna(
        df["original_listed_time"]
    )

    # LinkedIn timestamps may be Unix seconds or milliseconds
    numeric_dates = pd.to_numeric(date_values, errors="coerce")

    if numeric_dates.notna().any():
        median_value = numeric_dates.dropna().abs().median()
        unit = "ms" if median_value > 10**11 else "s"

        dates = pd.to_datetime(
            numeric_dates,
            unit=unit,
            errors="coerce",
            utc=True
        ).dt.tz_convert(None)

        # Handle any values stored as date strings
        missing = dates.isna()
        if missing.any():
            dates.loc[missing] = pd.to_datetime(
                date_values[missing],
                errors="coerce",
                utc=True
            ).dt.tz_convert(None)

        return dates

    return pd.to_datetime(
        date_values,
        errors="coerce",
        utc=True
    ).dt.tz_convert(None)


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"CSV not found: {INPUT_FILE}")

    print("Starting LinkedIn data adaptation...")

    first_chunk = True
    total_rows = 0

    for chunk in pd.read_csv(
        INPUT_FILE,
        chunksize=10000,
        low_memory=False
    ):
        # Check required columns
        required = list(COLUMN_MAPPING.keys()) + [
            "listed_time",
            "original_listed_time"
        ]

        missing = [col for col in required if col not in chunk.columns]
        if missing:
            raise ValueError(f"Missing columns: {missing}")

        # Select and rename columns
        jobs = chunk[list(COLUMN_MAPPING.keys())].rename(
            columns=COLUMN_MAPPING
        )

        # Convert posting date
        jobs["posted_date"] = convert_posted_date(chunk)

        # Add dataset source
        jobs["source"] = "LinkedIn"

        # Clean text columns
        for col in ["title", "company", "location", "description"]:
            jobs[col] = jobs[col].fillna("").astype(str).str.strip()

        # Save normalized data
        jobs.to_csv(
            OUTPUT_FILE,
            mode="w" if first_chunk else "a",
            header=first_chunk,
            index=False
        )

        total_rows += len(jobs)
        first_chunk = False

        print(f"Processed {total_rows:,} rows")

    print("\nLinkedIn adaptation completed!")
    print(f"Total rows processed: {total_rows:,}")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
