-- Run these checks after loading the student dataset.
-- Adjust the table name if your database uses a different name.

-- 1. Check duplicate student identifiers.
SELECT student_id, COUNT(*) AS record_count
FROM students
GROUP BY student_id
HAVING COUNT(*) > 1;

-- 2. Find rows with missing required values.
SELECT *
FROM students
WHERE student_id IS NULL
   OR department IS NULL
   OR year IS NULL
   OR attendance_pct IS NULL
   OR study_hours_daily IS NULL
   OR assignment_score IS NULL
   OR final_marks IS NULL
   OR grade IS NULL;

-- 3. Find values outside the documented ranges.
SELECT *
FROM students
WHERE attendance_pct NOT BETWEEN 0 AND 100
   OR study_hours_daily NOT BETWEEN 0 AND 24
   OR assignment_score NOT BETWEEN 0 AND 100
   OR final_marks NOT BETWEEN 0 AND 100
   OR year NOT BETWEEN 1 AND 6;

-- 4. Summarise pass rate by department (40 marks is the pass threshold).
SELECT
    department,
    COUNT(*) AS total_students,
    SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END) AS passed_students,
    ROUND(
        100.0 * SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0),
        2
    ) AS pass_rate_pct
FROM students
GROUP BY department
ORDER BY pass_rate_pct DESC;
