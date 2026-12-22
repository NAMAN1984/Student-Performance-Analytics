import unittest
import pandas as pd

from src.analyze import build_department_summary


class MetricBoundaryTests(unittest.TestCase):
    def test_mark_equal_to_pass_threshold_counts_as_pass(self):
        frame = pd.DataFrame([
            {"student_id": "A", "department": "CSE", "final_marks": 40,
             "attendance_pct": 75},
            {"student_id": "B", "department": "CSE", "final_marks": 39,
             "attendance_pct": 75},
        ])
        summary = build_department_summary(frame)
        self.assertEqual(summary.loc["CSE", "pass_rate"], 50.0)

    def test_department_groups_are_independent(self):
        frame = pd.DataFrame([
            {"student_id": "A", "department": "CSE", "final_marks": 80,
             "attendance_pct": 90},
            {"student_id": "B", "department": "ECE", "final_marks": 20,
             "attendance_pct": 60},
        ])
        summary = build_department_summary(frame)
        self.assertEqual(summary.loc["CSE", "pass_rate"], 100.0)
        self.assertEqual(summary.loc["ECE", "pass_rate"], 0.0)


if __name__ == "__main__":
    unittest.main()
