
"""Tests for the end-to-end data pipeline."""

import pandas as pd

from jsi import pipeline


def test_pipeline_run(tmp_path, monkeypatch, capsys):
    # Create temporary directories
    processed_dir = tmp_path / "data" / "processed"
    processed_dir.mkdir(parents=True)

    # Create a small synthetic raw dataset
    raw_data = pd.DataFrame({
        "job_id": [1, 2],
        "title": ["Data Analyst", "Python Developer"],
        "company": ["ABC", "XYZ"],
        "location": ["Hyderabad", "Bangalore"],
        "description": [
            "Python SQL Excel Power BI " * 5,
            "Python Java SQL Developer " * 5,
        ],
        "posted_date": ["2024-01-10", "2024-02-15"],
    })

    raw_csv = tmp_path / "jobs.csv"
    raw_data.to_csv(raw_csv, index=False)

    # Run pipeline from the temporary directory
    monkeypatch.chdir(tmp_path)

    pipeline.run(str(raw_csv), str(tmp_path / "test.duckdb"))

    # Check generated Parquet files
    assert (processed_dir / "jobs.parquet").exists()
    assert (processed_dir / "job_skills.parquet").exists()

    # Check output messages
    captured = capsys.readouterr()

    assert "[clean]" in captured.out
    assert "[skills]" in captured.out
    assert "[load]" in captured.out
    assert "Top 5 skills overall" in captured.out
    assert "Done in" in captured.out
