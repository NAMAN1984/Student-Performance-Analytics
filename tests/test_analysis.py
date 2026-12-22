import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.analyze import build_department_summary, load_and_validate_data


class StudentAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame([
            {
                "student_id": "S001", "department": "CSE", "year": 1,
                "attendance_pct": 90, "study_hours_daily": 3,
                "assignment_score": 80, "final_marks": 85, "grade": "A",
            },
            {
                "student_id": "S002", "department": "CSE", "year": 2,
                "attendance_pct": 70, "study_hours_daily": 2,
                "assignment_score": 60, "final_marks": 35, "grade": "D",
            },
            {
                "student_id": "S003", "department": "ECE", "year": 1,
                "attendance_pct": 80, "study_hours_daily": 4,
                "assignment_score": 75, "final_marks": 75, "grade": "B",
            },
        ])

    def write_csv(self, frame):
        temporary = tempfile.NamedTemporaryFile(suffix=".csv", delete=False)
        temporary.close()
        path = Path(temporary.name)
        frame.to_csv(path, index=False)
        self.addCleanup(path.unlink, missing_ok=True)
        return path

    def test_loads_valid_dataset(self):
        result = load_and_validate_data(self.write_csv(self.frame))
        self.assertEqual(len(result), 3)
        self.assertEqual(result["year"].dtype.kind, "i")

    def test_rejects_duplicate_student_ids(self):
        duplicate = pd.concat([self.frame, self.frame.iloc[[0]]], ignore_index=True)
        with self.assertRaisesRegex(ValueError, "unique"):
            load_and_validate_data(self.write_csv(duplicate))

    def test_rejects_out_of_range_marks(self):
        invalid = self.frame.copy()
        invalid.loc[0, "final_marks"] = 101
        with self.assertRaisesRegex(ValueError, "final_marks"):
            load_and_validate_data(self.write_csv(invalid))

    def test_department_summary_includes_pass_rate(self):
        summary = build_department_summary(self.frame)
        self.assertEqual(summary.loc["CSE", "students"], 2)
        self.assertEqual(summary.loc["CSE", "pass_rate"], 50.0)
        self.assertEqual(summary.loc["ECE", "pass_rate"], 100.0)


if __name__ == "__main__":
    unittest.main()
