# Day 28 - Project review: checks each item of the 12-point checklist against the REAL code.
# Run from this folder:  python review_project.py
# (Uses a temporary folder for data files; nothing is left behind.)
import contextlib
import io
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "StudentMarksManagement"))

from student_management.student import Student
from student_management.marks import validate_marks, calculate_average
from student_management.storage import save_student, load_students, find_student
import student_management

results = []


def check(feature, condition):
    results.append((feature, bool(condition)))


s = Student("Rahul", 101, [80, 85, 90])

check("1.  Create Student class", isinstance(s, Student))
check("2.  Store student name and roll number", s.name == "Rahul" and s.roll_no == 101)
check("3.  Store marks securely (private-style attribute)",
      not hasattr(s, "marks") and not hasattr(s, "__marks") and s.get_marks() == [80, 85, 90])
s.get_marks().append(0)
check("3b. get_marks() returns a copy (original not changed)", s.get_marks() == [80, 85, 90])
check("4.  Calculate percentage", s.calculate_percentage() == 85.0)

buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    s.display_details()
check("5.  Display student details",
      "Name: Rahul" in buffer.getvalue() and "Percentage: 85.00" in buffer.getvalue())

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "students.txt")

    for st in (s, Student("Priya", 102, [90, 95, 92]), Student("Amit", 103, [35, 40, 30])):
        save_student(st, path)
    check("6.  Add multiple student records", len(load_students(path)) == 3)
    check("7.  Search student by roll number",
          find_student(102, path).name == "Priya" and find_student(999, path) is None)
    check("8.  Save student records in a file",
          os.path.exists(path) and os.path.getsize(path) > 0)
    check("9.  Read student records from a file",
          [x.name for x in load_students(path)] == ["Rahul", "Priya", "Amit"])

    # Error handling
    try:
        validate_marks(150)
        invalid_marks_rejected = False
    except ValueError:
        invalid_marks_rejected = True

    with open(path, "a") as f:
        f.write("this line is broken\n104,Kiran,abc\n")
    with contextlib.redirect_stdout(io.StringIO()):
        survived_bad_lines = len(load_students(path)) == 3
    missing_ok = load_students(os.path.join(tmp, "missing.txt")) == []
    check("10. Handle invalid input and file errors",
          invalid_marks_rejected and survived_bad_lines and missing_ok)

pkg_path = os.path.dirname(student_management.__file__)
check("11. Organise code into modules and packages",
      os.path.exists(os.path.join(pkg_path, "__init__.py")))

Student.change_college("Test College")
check("12. Use class methods and static methods",
      s.college == "Test College" and Student.is_pass(40) and not Student.is_pass(39.9))

print("STUDENT MARKS MANAGEMENT - PROJECT REVIEW")
print("=" * 58)
for feature, ok in results:
    print(("[PASS] " if ok else "[FAIL] ") + feature)
passed = sum(ok for _, ok in results)
print(f"\n{passed}/{len(results)} checks passed")
print("\nStill open / ideas to carry forward: edit and delete records, sorting/ranking,")
print("grades, separate subject names, and a duplicate-roll check inside the Student layer.")
