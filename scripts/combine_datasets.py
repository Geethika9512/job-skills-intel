
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "processed"

LINKEDIN_FILE = DATA_DIR / "linkedin_normalized.csv"
NAUKRI_FILE = DATA_DIR / "naukri_normalized.csv"

OUTPUT_FILE = DATA_DIR / "jobs_combined.csv"


def main():

    print("Combining LinkedIn and Naukri datasets...")

    # Read both datasets
    linkedin = pd.read_csv(LINKEDIN_FILE)
    naukri = pd.read_csv(NAUKRI_FILE)

    print(f"LinkedIn rows: {len(linkedin):,}")
    print(f"Naukri rows: {len(naukri):,}")

    # Combine datasets
    combined = pd.concat(
        [linkedin, naukri],
        ignore_index=True
    )

    # Save combined dataset
    combined.to_csv(OUTPUT_FILE, index=False)

    print("\nDataset combination completed!")
    print(f"Total rows: {len(combined):,}")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
