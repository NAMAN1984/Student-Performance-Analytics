import unittest
import pandas as pd

from src.reporting import build_attendance_bands, build_year_summary


class ReportingEdgeCaseTests(unittest.TestCase):
    def test_single_year_summary(self):
        frame = pd.DataFrame([
            {"student_id": "X", "year": 3, "final_marks": 40}
        ])
        result = build_year_summary(frame)
        self.assertEqual(result.loc[3, "students"], 1)
        self.assertEqual(result.loc[3, "pass_rate"], 100.0)

    def test_attendance_at_zero_and_one_hundred(self):
        frame = pd.DataFrame([
            {"student_id": "X", "attendance_pct": 0, "final_marks": 50},
            {"student_id": "Y", "attendance_pct": 100, "final_marks": 80},
        ])
        result = build_attendance_bands(frame)
        self.assertEqual(int(result.students.sum()), 2)


if __name__ == "__main__":
    unittest.main()
