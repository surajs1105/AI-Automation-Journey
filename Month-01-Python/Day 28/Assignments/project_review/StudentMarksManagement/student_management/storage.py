# File handling for Student objects.
# File line format:  roll_no,name,mark1;mark2;mark3
from student_management.student import Student


def save_student(student, filename="students.txt"):
    marks_text = ";".join(str(m) for m in student.get_marks())
    try:
        with open(filename, "a") as file:
            file.write(f"{student.roll_no},{student.name},{marks_text}\n")
        return True
    except OSError:
        print("Unable to save the student record.")
        return False


def load_students(filename="students.txt"):
    students = []
    try:
        with open(filename, "r") as file:
            for line_number, line in enumerate(file, start=1):
                parts = line.strip().split(",")
                if len(parts) != 3:
                    print(f"Skipping malformed line {line_number}")
                    continue
                roll_no, name, marks_text = parts
                try:
                    marks = [float(m) for m in marks_text.split(";")]
                except ValueError:
                    print(f"Skipping line {line_number}: invalid marks")
                    continue
                students.append(Student(name, roll_no, marks))
    except FileNotFoundError:
        pass
    except OSError:
        print("Unable to read student records.")
    return students


def find_student(roll_no, filename="students.txt"):
    """Search by roll number (linear search, O(n)). Returns a Student or None."""
    for student in load_students(filename):
        if str(student.roll_no) == str(roll_no):
            return student
    return None
