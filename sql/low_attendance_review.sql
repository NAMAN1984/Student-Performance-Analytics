-- Identify aggregate outcomes for students below the chosen attendance threshold.
SELECT
    CASE WHEN attendance_pct < 75 THEN 'Below 75%' ELSE '75% and above' END
        AS attendance_group,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks,
    SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END) AS students_passing
FROM students
GROUP BY attendance_group
ORDER BY attendance_group;
