from .student import Student

students: list[Student] = []


def add_student(student: Student) -> None:
    students.append(student)


def display_students() -> list[str]:
    return [student.display() for student in students]


def calculate_average() -> float:
    if not students:
        return 0.0
    return sum(student.marks for student in students) / len(students)
