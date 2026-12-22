# Python 2: Accept a student ID and return the matching student record
import sys

students = [
    {"id": 101, "name": "Amit", "department": "CO"},
    {"id": 102, "name": "Priya", "department": "CO"},
    {"id": 103, "name": "Rohan", "department": "ME"},
    {"id": 104, "name": "Sneha", "department": "IT"},
]


def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def lookup(text):
    try:
        student_id = int(text)
    except ValueError:
        print(f"'{text}' is not a valid student ID")
        return
    student = find_student(student_id)
    print(student if student else f"No student with ID {student_id}")


if sys.stdin.isatty():
    lookup(input("Enter a student ID: "))          # interactive in a terminal
else:
    for sample in ("102", "999", "abc"):           # demo when run without a terminal
        print(f"ID {sample}:", end=" ")
        lookup(sample)
