# Reporting Module

The `src/reporting.py` module contains reusable cohort summaries:

- `build_year_summary`: student count, average marks and pass rate by study year.
- `build_attendance_bands`: record counts and average marks across attendance ranges.
- `numeric_relationships`: Pearson correlations for attendance, study hours, assignment scores and final marks.

These helpers expect validated data with the project column names. Correlation describes linear association only; it does not prove causation.
