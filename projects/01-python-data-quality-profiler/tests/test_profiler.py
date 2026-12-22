import tempfile
import unittest
from pathlib import Path

import pandas as pd

from src.profiler import profile_dataframe, profile_csv


class ProfileDataFrameTests(unittest.TestCase):
    def test_reports_dimensions_duplicates_and_missing_values(self):
        frame = pd.DataFrame({
            "customer": ["A", "B", "B"],
            "age": [20, None, None],
        })
        report = profile_dataframe(frame)

        self.assertEqual(report["dataset"]["row_count"], 3)
        self.assertEqual(report["dataset"]["column_count"], 2)
        self.assertEqual(report["dataset"]["duplicate_row_count"], 1)
        self.assertEqual(report["columns"]["age"]["missing_count"], 2)
        self.assertEqual(report["columns"]["age"]["missing_percent"], 66.67)

    def test_numeric_summary_ignores_missing_values(self):
        report = profile_dataframe(pd.DataFrame({"score": [2, 4, None]}))
        summary = report["columns"]["score"]["numeric_summary"]

        self.assertEqual(summary["min"], 2.0)
        self.assertEqual(summary["max"], 4.0)
        self.assertEqual(summary["mean"], 3.0)
        self.assertEqual(summary["median"], 3.0)

    def test_empty_dataframe_is_supported(self):
        report = profile_dataframe(pd.DataFrame())
        self.assertEqual(report["dataset"]["row_count"], 0)
        self.assertEqual(report["dataset"]["column_count"], 0)

    def test_profile_csv_rejects_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            profile_csv("this-file-should-not-exist.csv")


if __name__ == "__main__":
    unittest.main()
