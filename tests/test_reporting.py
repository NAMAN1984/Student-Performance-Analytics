import unittest
import pandas as pd

from src.reporting import build_attendance_bands, build_year_summary, numeric_relationships


class ReportingTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame([
            {"student_id": "A", "year": 1, "attendance_pct": 55,
             "study_hours_daily": 2, "assignment_score": 60, "final_marks": 35},
            {"student_id": "B", "year": 1, "attendance_pct": 80,
             "study_hours_daily": 3, "assignment_score": 80, "final_marks": 75},
            {"student_id": "C", "year": 2, "attendance_pct": 95,
             "study_hours_daily": 4, "assignment_score": 90, "final_marks": 85},
        ])

    def test_year_summary_counts_and_pass_rate(self):
        result = build_year_summary(self.frame)
        self.assertEqual(result.loc[1, "students"], 2)
        self.assertEqual(result.loc[1, "pass_rate"], 50.0)

    def test_attendance_bands_cover_each_record(self):
        result = build_attendance_bands(self.frame)
        self.assertEqual(int(result.students.sum()), len(self.frame))

    def test_correlation_matrix_is_square(self):
        result = numeric_relationships(self.frame)
        self.assertEqual(result.shape, (4, 4))
        self.assertEqual(result.loc["final_marks", "final_marks"], 1.0)


if __name__ == "__main__":
    unittest.main()
