# Project: student-related functions

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    return roll, name


def display_students(filename="students.txt"):
    try:
        with open(filename, "r") as file:
            records = file.readlines()
    except FileNotFoundError:
        print("Student records file not found.")
        return
    if not records:
        print("No student records available.")
        return
    for record in records:
        print(record.strip())


def load_marks(filename="students.txt"):
    """Return a list of all marks saved in the file (skips bad lines)."""
    marks = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    try:
                        marks.append(float(parts[2]))
                    except ValueError:
                        pass
    except FileNotFoundError:
        pass
    return marks
