import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.analyze import load_and_validate_data


class NumericValidationTests(unittest.TestCase):
    def load_modified(self, column, value):
        source = Path(__file__).resolve().parents[1] / "data" / "students.csv"
        frame = pd.read_csv(source)
        frame.loc[0, column] = value
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.csv"
            frame.to_csv(path, index=False)
            return load_and_validate_data(path)

    def test_rejects_non_numeric_marks(self):
        with self.assertRaisesRegex(ValueError, "numeric"):
            self.load_modified("final_marks", "not-a-score")

    def test_accepts_zero_study_hours(self):
        result = self.load_modified("study_hours_daily", 0)
        self.assertEqual(result.loc[0, "study_hours_daily"], 0)

    def test_rejects_fractional_year(self):
        with self.assertRaisesRegex(ValueError, "whole"):
            self.load_modified("year", 2.5)


if __name__ == "__main__":
    unittest.main()
