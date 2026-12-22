-- Compare assignment performance with final assessment outcomes.
SELECT
    department,
    COUNT(*) AS student_count,
    ROUND(AVG(assignment_score), 2) AS average_assignment_score,
    ROUND(AVG(final_marks), 2) AS average_final_marks,
    ROUND(AVG(final_marks - assignment_score), 2) AS average_score_difference
FROM students
GROUP BY department
ORDER BY department;
