# Analysis Methodology

## 1. Input

The analysis reads student records from `data/students.csv`. The expected columns and validation constraints are listed in [the data dictionary](data-dictionary.md).

## 2. Data validation

Before calculating metrics, the Python analysis checks required columns, missing values, unique student IDs, numeric fields and allowed ranges. Invalid input raises a clear `ValueError` rather than silently producing misleading metrics.

## 3. Performance measures

- **Average final marks:** mean of `final_marks`.
- **Pass rate:** share of records with `final_marks >= 40`.
- **Average attendance:** mean of `attendance_pct`.
- **Department summary:** student count, average marks, average attendance and pass rate for each department.

The pass threshold is a project-level assumption and should be changed if the institution uses a different rule.

## 4. Outputs

Running `python src/analyze.py` creates the `outputs/` directory with a department average marks chart and a cleaned CSV file. The dashboard in `app.py` provides interactive exploration of the source records.

## 5. Interpretation cautions

The dataset is a demonstration dataset. Correlation between study hours, attendance and marks does not establish causation. Small department or year groups can also make averages unstable, so group sizes should be considered alongside percentages.
