# Day 43 - Mini-project: Student JSON Manager (save as student_manager.py)
# The lesson's code stopped in the middle of display_students(); it is completed here.
import json

FILE_NAME = "students.json"


def add_student(name, branch, marks):
    try:
        with open(FILE_NAME, "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []
    except json.JSONDecodeError:
        print("Invalid JSON file")
        return

    student = {
        "name": name,
        "branch": branch,
        "marks": marks
    }
    students.append(student)

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

    print("Student added successfully")


def display_students():
    try:
        with open(FILE_NAME, "r") as file:
            students = json.load(file)
            for student in students:
                print(student)
    except FileNotFoundError:
        print("No student records found")
    except json.JSONDecodeError:
        print("Invalid JSON file")


if __name__ == "__main__":
    import os
    if os.path.exists(FILE_NAME):
        os.remove(FILE_NAME)               # start the demo with a clean file
    add_student("Suraj", "CSE", 90)
    add_student("Amit", "CSE", 85)
    display_students()
