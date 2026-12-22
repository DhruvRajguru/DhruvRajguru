# Python Data Quality Profiler

A small, reproducible data-engineering utility that profiles a CSV before analysis. It reports dataset dimensions, duplicate rows, missingness, unique values, inferred data types, and numeric summaries. The tool exports a machine-readable JSON report.

## Why this project

Data quality checks are an essential first step in analytics and machine learning. This project demonstrates Python, Pandas, defensive input handling, CLI design, JSON reporting, and unit testing.

## Features

- CSV loading with clear error messages
- Row and column counts, including duplicate-row count
- Per-column missing values and missing percentage
- Unique-value counts and up to five example values
- Numeric minimum, maximum, mean, and median
- JSON output suitable for downstream automation
- Unit tests using temporary files

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/profiler.py data/customers_sample.csv --output reports/profile.json
python -m unittest discover -s tests -v
```

## Example dataset

`data/customers_sample.csv` is a tiny, explicitly synthetic dataset created for demonstrating the profiler. It contains missing values and a duplicate row on purpose. Do not treat it as real customer data or use it to draw business conclusions.

## Output

The JSON report includes:
- `dataset`: row count, column count, duplicate-row count
- `columns`: type, missing count/percentage, unique count, examples, and numeric summary when applicable

## Data and licensing

No external dataset is used. The included sample records are synthetic and are provided for educational demonstration.

## Limitations

- CSV type inference depends on Pandas and may not match a formal data dictionary.
- The profiler reads the full CSV into memory; it is intended for small and medium files, not distributed-scale data.
- It does not infer business rules, validate personally identifiable information, or decide whether a value is semantically correct.
- Missingness percentages are descriptive and do not establish why values are missing.

## Project status

Core CLI, JSON reporting, synthetic example data, and unit tests are included. Run the test command above to validate the current checkout.
