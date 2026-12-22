SELECT
    CASE
        WHEN attendance_pct < 60 THEN 'Below 60'
        WHEN attendance_pct < 75 THEN '60-75'
        WHEN attendance_pct < 90 THEN '75-90'
        ELSE '90-100'
    END AS attendance_band,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks
FROM students
GROUP BY attendance_band
ORDER BY MIN(attendance_pct);
