import unittest

from src.analyze import build_department_summary, load_and_validate_data


class SampleMetricTests(unittest.TestCase):
    def test_sample_metrics_stay_within_expected_bounds(self):
        frame = load_and_validate_data()
        self.assertGreaterEqual(frame.final_marks.mean(), 0)
        self.assertLessEqual(frame.final_marks.mean(), 100)
        self.assertGreaterEqual(frame.attendance_pct.mean(), 0)
        self.assertLessEqual(frame.attendance_pct.mean(), 100)

    def test_department_pass_rates_are_percentages(self):
        summary = build_department_summary(load_and_validate_data())
        self.assertTrue(summary.pass_rate.between(0, 100).all())


if __name__ == "__main__":
    unittest.main()
