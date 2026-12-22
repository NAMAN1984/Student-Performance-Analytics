CREATE TABLE IF NOT EXISTS students (
  student_id TEXT PRIMARY KEY,
  department TEXT NOT NULL,
  year INTEGER NOT NULL CHECK (year BETWEEN 1 AND 6),
  attendance_pct REAL NOT NULL CHECK (attendance_pct BETWEEN 0 AND 100),
  study_hours_daily REAL NOT NULL CHECK (study_hours_daily BETWEEN 0 AND 24),
  assignment_score REAL NOT NULL CHECK (assignment_score BETWEEN 0 AND 100),
  final_marks REAL NOT NULL CHECK (final_marks BETWEEN 0 AND 100),
  grade TEXT NOT NULL
);
