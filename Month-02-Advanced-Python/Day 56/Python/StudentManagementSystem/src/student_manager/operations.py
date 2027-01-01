from .student import Student
from .storage import save_students, load_students

students: list[Student] = [
    Student(
        item["roll_no"],
        item["name"],
        item["marks"]
    )
    for item in load_students()
]


def add_student(student: Student) -> bool:
    if search_student(student.roll_no):
        return False

    if not is_valid_student(
        student.roll_no,
        student.name,
        student.marks
    ):
        return False

    students.append(student)
    save_students(students)

    return True


def display_students() -> list[str]:
    return [student.display() for student in students]


def calculate_average() -> float:
    if not students:
        return 0.0
    return sum(student.marks for student in students) / len(students)

def search_student(roll_no: int) -> Student | None:
    for student in students:
        if student.roll_no == roll_no:
            return student
    return None


def update_student(roll_no: int, name: str, marks: float) -> bool:

    student = search_student(roll_no)

    if not student:
        return False

    if not is_valid_student(roll_no, name, marks):
        return False

    student.name = name.strip()
    student.marks = marks

    save_students(students)

    return True


def delete_student(roll_no: int) -> bool:

    student = search_student(roll_no)

    if student:
        students.remove(student)
        save_students(students)

        return True

    return False

def is_valid_student(roll_no: int, name: str, marks: float) -> bool:
    if roll_no <= 0:
        return False

    if not name.strip():
        return False

    if not 0 <= marks <= 100:
        return False

    return True