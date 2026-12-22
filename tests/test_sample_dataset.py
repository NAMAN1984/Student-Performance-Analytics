import unittest
from pathlib import Path

import pandas as pd

from src.analyze import build_department_summary, load_and_validate_data


class StudentAnalysisIntegrationTests(unittest.TestCase):
    def test_repository_sample_dataset_passes_validation(self):
        data_path = Path(__file__).resolve().parents[1] / "data" / "students.csv"
        frame = load_and_validate_data(data_path)
        self.assertGreater(len(frame), 0)
        self.assertTrue(frame["student_id"].is_unique)
        self.assertTrue(frame["final_marks"].between(0, 100).all())

    def test_department_summary_covers_all_departments(self):
        data_path = Path(__file__).resolve().parents[1] / "data" / "students.csv"
        frame = load_and_validate_data(data_path)
        summary = build_department_summary(frame)
        self.assertEqual(set(summary.index), set(frame["department"].unique()))
        self.assertTrue(summary["pass_rate"].between(0, 100).all())


if __name__ == "__main__":
    unittest.main()
