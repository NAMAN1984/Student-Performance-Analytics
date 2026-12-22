# Student Performance Analytics

An academic data-analysis project exploring how attendance, study hours and assignment scores relate to final marks.

## Stack
Python, Pandas, Matplotlib, Streamlit, SQL (SQLite)

## Features
- Dataset validation and summary metrics
- Department-wise performance analysis
- Attendance vs marks visualization
- SQL queries for department, attendance-band and year-wise analysis
- Interactive Streamlit dashboard with department/year filters

## Run
```bash
pip install -r requirements.txt
python src/analyze.py
streamlit run app.py
```

The included CSV is synthetic sample data created for demonstration. It is not institutional student data.

## Project documentation

- [Dataset field definitions](docs/data-dictionary.md)
- [Analysis methodology and metric definitions](docs/analysis-methodology.md)
- [SQL data quality checks](sql/data_quality_checks.sql)

## Tests

Run the validation and summary tests with:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the same unit-test command for pushes and pull requests to `main`.
