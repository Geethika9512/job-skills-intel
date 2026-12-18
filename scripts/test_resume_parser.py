
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "src"))

from jsi.resume_parser import extract_resume_text

# Put a sample PDF resume inside data/raw/
pdf_path = BASE_DIR / "data" / "raw" / "sample_resume.pdf"

if not pdf_path.exists():
    print("Please add sample_resume.pdf to data/raw/")
else:
    try:
        resume_text = extract_resume_text(pdf_path)

        print("========== PDF RESUME EXTRACTION ==========")
        print("Resume text extracted successfully!")
        print("\nExtracted text preview:\n")
        print(resume_text[:1000])
        print("\nTotal characters:", len(resume_text))

    except ValueError as error:
        print("Extraction warning:", error)
