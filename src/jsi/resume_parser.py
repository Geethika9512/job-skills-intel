
"""Extract text from PDF resumes using pdfplumber."""

import pdfplumber


def extract_resume_text(pdf_file) -> str:
    """Extract readable text from a PDF resume."""

    extracted_pages = []

    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            extracted_pages.append(text)

    resume_text = "\n".join(extracted_pages).strip()

    if not resume_text:
        raise ValueError(
            "No readable text found. Please upload a text-based PDF resume."
        )

    return resume_text
