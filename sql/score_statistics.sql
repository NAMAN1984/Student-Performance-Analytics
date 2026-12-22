-- Basic score distribution by department.
SELECT
    department,
    COUNT(*) AS student_count,
    MIN(final_marks) AS minimum_marks,
    MAX(final_marks) AS maximum_marks,
    ROUND(AVG(final_marks), 2) AS average_marks
FROM students
GROUP BY department
ORDER BY average_marks DESC;
