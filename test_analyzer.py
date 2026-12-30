import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

import analyzer

HEADER = "id,name,python,sql,math,attendance\n"


class AnalyzerTest(unittest.TestCase):
    def load(self, rows):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "students.csv")
            with open(path, "w", encoding="utf-8") as f:
                f.write(HEADER + rows)
            out = io.StringIO()
            with redirect_stdout(out):
                students = analyzer.load_students(path)
        return students, out.getvalue()

    def test_grade_limits(self):
        self.assertEqual([analyzer.get_grade(x) for x in (90, 75, 60, 40, 39)], ["A", "B", "C", "D", "F"])

    def test_average(self):
        students, _ = self.load("1,raj,75,76,77,95\n")
        self.assertEqual(students, [{"name": "raj", "average": 76.0, "grade": "B", "attendance": 95}])

    def test_bad_row_is_skipped_and_reported(self):
        students, out = self.load("1,raj,75,76,77,95\n2,bad,,70,70,80\n3,short\n")
        self.assertEqual([s["name"] for s in students], ["raj"])
        self.assertIn("Line 3 skipped", out)
        self.assertIn("Line 4 skipped", out)

    def test_empty_file(self):
        self.assertEqual(self.load("")[0], [])

    def test_ties_show_every_name(self):
        students, _ = self.load("1,a,90,90,90,95\n2,b,90,90,90,95\n3,c,50,50,50,95\n")
        analyzer.all_students[:] = students
        self.addCleanup(analyzer.all_students.clear)
        self.assertEqual(analyzer.names_with(90.0), "a, b")


if __name__ == "__main__":
    unittest.main()
