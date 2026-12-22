-- Count students in each department-grade combination.
SELECT
    department,
    SUM(CASE WHEN grade = 'A' THEN 1 ELSE 0 END) AS grade_a,
    SUM(CASE WHEN grade = 'B' THEN 1 ELSE 0 END) AS grade_b,
    SUM(CASE WHEN grade = 'C' THEN 1 ELSE 0 END) AS grade_c,
    SUM(CASE WHEN grade = 'D' THEN 1 ELSE 0 END) AS grade_d,
    COUNT(*) AS total_students
FROM students
GROUP BY department
ORDER BY department;
