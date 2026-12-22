SELECT
    year,
    grade,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks
FROM students
GROUP BY year, grade
ORDER BY year, grade;
