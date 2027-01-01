import unittest

from student_manager import (
    Student,
    add_student,
    display_students,
    calculate_average,
    search_student,
    update_student,
    delete_student
)

import student_manager.operations as operations


class TestStudentManagementSystem(unittest.TestCase):

    def setUp(self):
        # Start every test with an empty student list
        operations.students.clear()

    def test_add_student(self):
        student = Student(101, "Rahul", 85)

        result = add_student(student)

        self.assertTrue(result)
        self.assertEqual(len(operations.students), 1)

    def test_duplicate_roll_number(self):
        add_student(Student(101, "Rahul", 85))

        result = add_student(Student(101, "Amit", 90))

        self.assertFalse(result)
        self.assertEqual(len(operations.students), 1)

    def test_search_student(self):
        add_student(Student(101, "Rahul", 85))

        result = search_student(101)

        self.assertEqual(result.name, "Rahul")

    def test_update_student(self):
        add_student(Student(101, "Rahul", 85))

        result = update_student(101, "Rahul Sharma", 95)

        self.assertTrue(result)
        self.assertEqual(search_student(101).marks, 95)

    def test_delete_student(self):
        add_student(Student(101, "Rahul", 85))

        result = delete_student(101)

        self.assertTrue(result)
        self.assertIsNone(search_student(101))

    def test_calculate_average(self):
        add_student(Student(101, "Rahul", 80))
        add_student(Student(102, "Priya", 100))

        result = calculate_average()

        self.assertEqual(result, 90)

    def test_invalid_marks(self):
        result = operations.is_valid_student(101, "Rahul", 105)

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()