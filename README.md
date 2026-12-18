# Job Market Skills Intelligence

A Python-based Data Analytics project that analyzes job market trends, identifies in-demand skills, and evaluates resume compatibility with job descriptions.

**GitHub Repository:** https://github.com/Geethika9512/job-skills-intel

## Project Overview

Job Market Skills Intelligence (JSI) helps users understand skill demands across job postings and assess how well a resume matches a particular job description.

The project combines data cleaning, NLP-based skill extraction, DuckDB analytics, resume matching, and an interactive Streamlit dashboard.

## Key Features

- **Data Cleaning:** Standardizes job postings, handles missing values, and removes duplicates.
- **Skill Extraction:** Uses spaCy PhraseMatcher and a curated skill taxonomy.
- **Job Market Analytics:** Identifies top skills, monthly trends, and skill co-occurrence.
- **Resume Matcher:** Compares resumes with job descriptions using skill coverage and TF-IDF similarity.
- **Interactive Dashboard:** Visualizes job market insights and resume matching results.
- **Automated Testing:** Includes unit and integration tests using pytest.

## Project Results

| Metric | Result |
|---|---:|
| Combined job postings | 145,849 |
| Cleaned job postings | 126,092 |
| Extracted job-skill records | 110,819 |
| Automated tests passed | 21 |
| Test coverage | 98% |

## Dashboard Screenshots

### 1. Skill Demand Dashboard

![Skill Demand Dashboard](screenshots/skill-demand.jpg)

### 2. Skill Analytics

![Skill Analytics](screenshots/skill-analytics.jpg)

### 3. Resume Matcher

![Resume Matcher](screenshots/resume-matcher.jpg)

## Technology Stack

- Python 3.11
- Pandas
- spaCy
- DuckDB
- Scikit-learn
- pdfplumber
- Streamlit
- Plotly
- Pytest
- Ruff


## System Architecture

```mermaid
flowchart TD
    A["Raw Job Datasets<br/>LinkedIn CSV + Naukri CSV"]
    B["Data Cleaning & Preprocessing<br/>Pandas"]
    C["Skill Extraction Engine<br/>spaCy PhraseMatcher + Skill Taxonomy"]
    D[("DuckDB Database<br/>Jobs + Job Skills")]
    E["Analytics Engine<br/>Top Skills + Monthly Trends<br/>Skill Co-occurrence"]
    F["Resume Parser<br/>PDF / TXT - pdfplumber"]
    G["Resume Matcher<br/>70% Skill Coverage<br/>30% TF-IDF Similarity"]
    H["Streamlit Dashboard"]
    I["Skill Demand Dashboard"]
    J["Resume Matching Results"]

    A --> B
    B --> C
    B --> D
    C --> D
    D --> E
    E --> H
    F --> G
    G --> J
    H --> I
    J --> H
```



## Project Structure

```text
job-skills-intel/
├── app/
│   └── streamlit_app.py
├── config/
│   └── skills_taxonomy.csv
├── data/
│   ├── raw/
│   └── processed/
├── scripts/
├── src/
│   └── jsi/
│       ├── analytics.py
│       ├── clean.py
│       ├── matcher.py
│       ├── pipeline.py
│       ├── resume_parser.py
│       └── skills.py
├── tests/
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Geethika9512/job-skills-intel.git
cd job-skills-intel
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Prepare the datasets

Place the required source job-posting CSV files in `data/raw/`.

The raw datasets and generated database are excluded from this GitHub repository.

### 6. Run the dashboard

```bash
streamlit run app/streamlit_app.py
```

## Run Tests

```bash
python -m pytest --cov=jsi --cov-report=term-missing
```

## Code Quality

Run Ruff to check code quality:

```bash
ruff check .
```

## Resume Matching Methodology

The resume matcher calculates an overall fit score using:

- **Skill Coverage:** 70%
- **TF-IDF Text Similarity:** 30%

The application displays:
- Overall resume match score
- Skill coverage
- Text similarity
- Matched skills
- Missing skills

PDF resumes are processed using pdfplumber, while TXT files are also supported.

## Testing Results

- 21 automated tests passed.
- Overall test coverage: 98%.

## Project Status

Developed as part of a Data Analytics Internship project at Techyred Software Labs.
