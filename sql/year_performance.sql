-- Compare average marks and pass rates across study years.
SELECT
    year,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks,
    ROUND(AVG(attendance_pct), 2) AS average_attendance,
    ROUND(100.0 * SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0), 2) AS pass_rate_pct
FROM students
GROUP BY year
ORDER BY year;
