# Student Dataset Dictionary

The source dataset is `data/students.csv`. Each row represents one student record.

| Field | Meaning | Expected values |
|---|---|---|
| `student_id` | Unique student identifier | Non-empty, unique text |
| `department` | Student's academic department | Department name |
| `year` | Current year of study | Whole number from 1 to 6 |
| `attendance_pct` | Attendance percentage | 0 to 100 |
| `study_hours_daily` | Average daily study hours | 0 to 24 |
| `assignment_score` | Assignment score | 0 to 100 |
| `final_marks` | Final examination marks | 0 to 100 |
| `grade` | Recorded letter grade | Text category |

## Validation rules

- All required columns and values must be present.
- Student IDs must be unique.
- Attendance, assignment scores and final marks must stay within 0–100.
- Daily study hours must stay within 0–24.
- Year of study must be a whole number from 1 to 6.

## Derived metrics

- **Pass rate:** percentage of students with final marks of at least 40.
- **Average marks:** arithmetic mean of final marks.
- **Average attendance:** arithmetic mean of attendance percentages.

The validation rules are implemented in `src/analyze.py`.
