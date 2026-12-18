
from pathlib import Path

import pandas as pd

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR / "data" / "raw" / "naukri_com-job_sample.csv"
)

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "naukri_normalized.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Naukri column mapping
COLUMN_MAPPING = {
    "jobid": "job_id",
    "jobtitle": "title",
    "company": "company",
    "joblocation_address": "location",
    "jobdescription": "description",
    "postdate": "posted_date"
}


def main():

    print("Starting Naukri data adaptation...")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"File not found: {INPUT_FILE}")

    first_chunk = True
    total_rows = 0

    for chunk in pd.read_csv(
        INPUT_FILE,
        chunksize=10000,
        low_memory=False
    ):

        # Check required source columns
        missing = [
            col for col in COLUMN_MAPPING
            if col not in chunk.columns
        ]

        if missing:
            raise ValueError(f"Missing columns: {missing}")

        # Select and rename columns
        jobs = chunk[list(COLUMN_MAPPING.keys())].rename(
            columns=COLUMN_MAPPING
        )

        # Convert posting date
        jobs["posted_date"] = pd.to_datetime(
            jobs["posted_date"],
            errors="coerce"
        )

        # Clean text columns
        for col in ["title", "company", "location", "description"]:
            jobs[col] = (
                jobs[col]
                .fillna("")
                .astype(str)
                .str.strip()
            )

        # Keep job IDs as strings
        jobs["job_id"] = jobs["job_id"].fillna("").astype(str)

        # Add source information
        jobs["source"] = "Naukri"

        # Save normalized output
        jobs.to_csv(
            OUTPUT_FILE,
            mode="w" if first_chunk else "a",
            header=first_chunk,
            index=False
        )

        total_rows += len(jobs)
        first_chunk = False

        print(f"Processed {total_rows:,} rows")

    print("\nNaukri adaptation completed!")
    print(f"Total rows processed: {total_rows:,}")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
