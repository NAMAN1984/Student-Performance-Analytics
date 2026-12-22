-- Grade distribution by department.
SELECT
    department,
    grade,
    COUNT(*) AS student_count,
    ROUND(100.0 * COUNT(*) /
        NULLIF(SUM(COUNT(*)) OVER (PARTITION BY department), 0), 2) AS department_share_pct
FROM students
GROUP BY department, grade
ORDER BY department, student_count DESC, grade;
