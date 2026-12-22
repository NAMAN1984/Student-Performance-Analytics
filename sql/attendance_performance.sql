-- Compare attendance bands using the project pass threshold of 40.
WITH attendance_groups AS (
    SELECT
        CASE
            WHEN attendance_pct < 60 THEN 'Below 60%'
            WHEN attendance_pct < 75 THEN '60-74%'
            WHEN attendance_pct < 90 THEN '75-89%'
            ELSE '90% and above'
        END AS attendance_band,
        final_marks
    FROM students
)
SELECT
    attendance_band,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks,
    ROUND(100.0 * SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0), 2) AS pass_rate_pct
FROM attendance_groups
GROUP BY attendance_band
ORDER BY MIN(CASE attendance_band
    WHEN 'Below 60%' THEN 1
    WHEN '60-74%' THEN 2
    WHEN '75-89%' THEN 3
    ELSE 4
END);
