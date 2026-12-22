-- Explore marks by daily study-hours band.
WITH study_groups AS (
    SELECT
        CASE
            WHEN study_hours_daily < 2 THEN 'Under 2 hours'
            WHEN study_hours_daily < 4 THEN '2 to under 4 hours'
            ELSE '4 hours or more'
        END AS study_band,
        final_marks
    FROM students
)
SELECT
    study_band,
    COUNT(*) AS student_count,
    ROUND(AVG(final_marks), 2) AS average_marks
FROM study_groups
GROUP BY study_band
ORDER BY CASE study_band
    WHEN 'Under 2 hours' THEN 1
    WHEN '2 to under 4 hours' THEN 2
    ELSE 3
END;
