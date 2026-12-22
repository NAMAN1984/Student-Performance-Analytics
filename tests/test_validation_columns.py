import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.analyze import load_and_validate_data


class ColumnValidationTests(unittest.TestCase):
    def test_rejects_missing_column(self):
        frame = pd.DataFrame([{
            "student_id": "S1", "department": "CSE", "year": 1,
            "attendance_pct": 90, "study_hours_daily": 2,
            "assignment_score": 80, "final_marks": 75
        }])
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.csv"
            frame.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "Missing columns"):
                load_and_validate_data(path)

    def test_allows_unrelated_extra_column(self):
        source = Path(__file__).resolve().parents[1] / "data" / "students.csv"
        frame = pd.read_csv(source)
        frame["source_note"] = "sample"
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.csv"
            frame.to_csv(path, index=False)
            result = load_and_validate_data(path)
        self.assertIn("source_note", result.columns)


if __name__ == "__main__":
    unittest.main()
