import unittest
import pandas as pd

from src.analyze import build_department_summary


class SummaryEdgeCaseTests(unittest.TestCase):
    def test_single_student_department(self):
        frame = pd.DataFrame([{
            "student_id": "S1", "department": "IT",
            "final_marks": 76, "attendance_pct": 88
        }])
        summary = build_department_summary(frame)
        self.assertEqual(summary.loc["IT", "students"], 1)
        self.assertEqual(summary.loc["IT", "avg_marks"], 76.0)
        self.assertEqual(summary.loc["IT", "pass_rate"], 100.0)

    def test_summary_orders_departments_by_average_marks(self):
        frame = pd.DataFrame([
            {"student_id": "A", "department": "Low", "final_marks": 30,
             "attendance_pct": 50},
            {"student_id": "B", "department": "High", "final_marks": 90,
             "attendance_pct": 95},
        ])
        summary = build_department_summary(frame)
        self.assertEqual(list(summary.index), ["High", "Low"])


if __name__ == "__main__":
    unittest.main()
