import unittest
from student_manager import Student


class TestStudent(unittest.TestCase):
    def test_student_attributes(self):
        student = Student(10, "Riya", 88)
        self.assertEqual(student.roll_no, 10)
        self.assertEqual(student.name, "Riya")
        self.assertEqual(student.marks, 88)

    def test_display_format(self):
        student = Student(10, "Riya", 88)
        self.assertEqual(student.display(), "Roll No: 10 | Name: Riya | Marks: 88")

    def test_marks_are_stored(self):
        student = Student(2, "Aman", 75)
        self.assertGreaterEqual(student.marks, 0)


if __name__ == "__main__":
    unittest.main()
