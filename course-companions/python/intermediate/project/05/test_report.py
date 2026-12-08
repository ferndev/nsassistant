import unittest
from report import Result, averages, parse_result

class ReportTests(unittest.TestCase):
    def test_groups_grades(self):
        rows = iter([Result(10, 60), Result(12, 90), Result(10, 80)])
        self.assertEqual(averages(rows), {10: 70.0, 12: 90.0})

    def test_empty_and_zero(self):
        self.assertEqual(averages([]), {})
        self.assertEqual(averages([Result(10, 0)]), {10: 0.0})

    def test_rejects_out_of_range_mark(self):
        with self.assertRaisesRegex(ValueError, "mark"):
            parse_result({"grade": "10", "mark": "101"})
