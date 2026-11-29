import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Source_Code"))

from student_operations import (
    add_student, search_student, update_student, delete_student,
    calculate_average, calculate_grade, calculate_attendance, generate_report
)
from file_handler import save_data, load_data
from report_generator import save_report


def sample_student():
    return {
        "roll_number": "101",
        "registration_number": "REG101",
        "name": "Sample Student",
        "department": "AIDS",
        "email": "student@example.com",
        "address": "Kopargaon",
        "marks": {"Python": 80, "Maths": 90},
        "attendance": {"Python": 85, "Maths": 95}
    }


class StudentTests(unittest.TestCase):
    def setUp(self):
        self.students = {}

    def test_add_and_search(self):
        add_student(self.students, sample_student())
        self.assertEqual(search_student(self.students, "101")["name"], "Sample Student")

    def test_duplicate_roll(self):
        add_student(self.students, sample_student())
        with self.assertRaises(ValueError):
            add_student(self.students, sample_student())

    def test_invalid_marks(self):
        student = sample_student()
        student["marks"]["Python"] = 101
        with self.assertRaises(ValueError):
            add_student(self.students, student)

    def test_update(self):
        add_student(self.students, sample_student())
        update_student(self.students, "101", "department", "Computer")
        self.assertEqual(self.students["101"]["department"], "Computer")

    def test_update_missing(self):
        with self.assertRaises(KeyError):
            update_student(self.students, "999", "name", "Unknown")

    def test_delete(self):
        add_student(self.students, sample_student())
        self.assertTrue(delete_student(self.students, "101"))
        self.assertFalse(delete_student(self.students, "101"))

    def test_average_grade_attendance(self):
        student = sample_student()
        self.assertEqual(calculate_average(student), 85)
        self.assertEqual(calculate_grade(85), "A")
        self.assertEqual(calculate_attendance(student), 90)

    def test_grade_limits(self):
        self.assertEqual(calculate_grade(90), "A+")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(49.9), "F")

    def test_report_text(self):
        self.assertIn("Sample Student", generate_report(sample_student()))

    def test_json_persistence(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.json"
            add_student(self.students, sample_student())
            save_data(self.students, path)
            self.assertEqual(load_data(path)["101"]["name"], "Sample Student")

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "nested" / "students.json"
            self.assertEqual(load_data(path), {})
            self.assertTrue(path.exists())

    def test_report_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = save_report(sample_student(), folder)
            self.assertTrue(path.exists())
            self.assertIn("STUDENT ACADEMIC REPORT", path.read_text(encoding="utf-8"))


    def test_boundary_values_zero_and_hundred(self):
        student = sample_student()
        student["marks"] = {"Minimum": 0, "Maximum": 100}
        student["attendance"] = {"Minimum": 0, "Maximum": 100}
        add_student(self.students, student)
        self.assertEqual(calculate_average(student), 50)
        self.assertEqual(calculate_attendance(student), 50)

    def test_invalid_attendance(self):
        student = sample_student()
        student["attendance"]["Python"] = 100.1
        with self.assertRaises(ValueError):
            add_student(self.students, student)

    def test_invalid_grade_boundary(self):
        with self.assertRaises(ValueError):
            calculate_grade(100.1)

    def test_invalid_json_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.json"
            path.write_text("{invalid json", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_data(path)

    def test_crud_file_integration(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "students.json"
            add_student(self.students, sample_student())
            save_data(self.students, path)
            loaded = load_data(path)
            update_student(loaded, "101", "department", "Computer")
            save_data(loaded, path)
            loaded = load_data(path)
            self.assertEqual(loaded["101"]["department"], "Computer")
            self.assertTrue(delete_student(loaded, "101"))
            save_data(loaded, path)
            self.assertEqual(load_data(path), {})


if __name__ == "__main__":
    unittest.main()
