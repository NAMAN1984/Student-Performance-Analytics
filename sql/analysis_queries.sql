-- Department-wise average marks
SELECT department, COUNT(*) AS students, ROUND(AVG(final_marks), 2) AS avg_marks
FROM students GROUP BY department ORDER BY avg_marks DESC;

-- Average marks by attendance band
SELECT CASE
  WHEN attendance_pct < 60 THEN 'Below 60%'
  WHEN attendance_pct < 75 THEN '60-74%'
  WHEN attendance_pct < 90 THEN '75-89%'
  ELSE '90% and above'
END AS attendance_band,
COUNT(*) AS students, ROUND(AVG(final_marks), 2) AS avg_marks
FROM students GROUP BY attendance_band;

-- Year-wise pass percentage
SELECT year,
ROUND(100.0 * SUM(CASE WHEN final_marks >= 40 THEN 1 ELSE 0 END) / COUNT(*), 2) AS pass_pct
FROM students GROUP BY year ORDER BY year;
