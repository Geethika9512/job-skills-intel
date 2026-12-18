\# Job Market Skills Intelligence



A Python-based Data Analytics project that analyzes job market trends, identifies in-demand technical skills, and evaluates resume compatibility with job descriptions.



\## Project Overview



Job Market Skills Intelligence (JSI) helps users understand current skill demands across job postings and assess how well a resume matches a particular job description.



The project processes job posting datasets, extracts skills using NLP, performs analytics using DuckDB, and presents insights through an interactive Streamlit dashboard.



\## Key Features



\- \*\*Data Cleaning:\*\* Standardizes job postings, handles missing values, and removes duplicates.

\- \*\*Skill Extraction:\*\* Uses spaCy PhraseMatcher and a curated skill taxonomy.

\- \*\*Job Market Analytics:\*\* Identifies top skills, monthly trends, and skill co-occurrence.

\- \*\*Resume Matcher:\*\* Compares resumes with job descriptions using skill coverage and TF-IDF similarity.

\- \*\*Interactive Dashboard:\*\* Visualizes job market insights and resume matching results.

\- \*\*Automated Testing:\*\* Includes unit and integration tests with pytest.



\## Technology Stack



\- Python 3.11

\- Pandas

\- spaCy

\- DuckDB

\- Scikit-learn

\- pdfplumber

\- Streamlit

\- Plotly

\- Pytest

\- Ruff



\## Project Structure



```text

job-skills-intel/

├── app/

│   └── streamlit\_app.py

├── config/

│   └── skills\_taxonomy.csv

├── data/

│   ├── raw/

│   └── processed/

├── eval/

├── scripts/

├── src/

│   └── jsi/

│       ├── analytics.py

│       ├── clean.py

│       ├── matcher.py

│       ├── pipeline.py

│       ├── resume\_parser.py

│       └── skills.py

├── tests/

├── .gitignore

├── pyproject.toml

├── requirements.txt

└── README.md

```



\## Installation



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd job-skills-intel

```



Create a virtual environment:



```bash

python -m venv .venv

```



Activate it on Windows:



```powershell

.venv\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

python -m pip install -r requirements.txt

```



\## Run the Dashboard



```bash

streamlit run app/streamlit\_app.py

```



\## Run Tests



```bash

python -m pytest --cov=jsi --cov-report=term-missing

```



\## Code Quality



Check code quality using Ruff:



```bash

ruff check .

```



\## Resume Matching Methodology



The resume matcher calculates a fit score using:



\- Skill Coverage: 70%

\- TF-IDF Text Similarity: 30%



It displays the overall match score, matched skills, and missing skills.



\## Testing



\- 21 automated tests passed.

\- Overall test coverage: 98%.



\## Project Status



Developed as part of a Data Analytics Internship project at Techyred Software Labs.
