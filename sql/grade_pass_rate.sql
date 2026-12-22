SELECT
    grade,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks,
    ROUND(100.0 * SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END) / COUNT(*), 2)
        AS pass_rate_pct
FROM students
GROUP BY grade
ORDER BY average_marks DESC;
