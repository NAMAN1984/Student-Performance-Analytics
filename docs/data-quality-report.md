# Sample Data Quality Report

The project validation pipeline checks:
- Required columns are present.
- The dataset is not empty.
- Student IDs are populated and unique.
- Required fields are not null.
- Attendance, assignment scores and final marks fall between 0 and 100.
- Daily study hours fall between 0 and 24.
- Study year is a whole number from 1 to 6.

The validation rules are implemented in `src/analyze.py` and covered by unit tests. Re-run the checks after replacing or editing the CSV. This document describes checks performed by the code; it is not a claim that every external dataset has been audited.
