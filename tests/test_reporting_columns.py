import unittest
import pandas as pd

from src.reporting import numeric_relationships


class ReportingColumnTests(unittest.TestCase):
    def test_correlation_columns_are_explicit_and_ordered(self):
        frame = pd.DataFrame({
            "attendance_pct": [50, 70, 90],
            "study_hours_daily": [1, 2, 3],
            "assignment_score": [40, 60, 80],
            "final_marks": [45, 65, 85],
        })
        result = numeric_relationships(frame)
        self.assertEqual(
            list(result.columns),
            ["attendance_pct", "study_hours_daily", "assignment_score", "final_marks"],
        )


if __name__ == "__main__":
    unittest.main()
