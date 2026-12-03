# Student Marks Management System - OOP + modules + file handling
# Run from this folder:  python main.py
from student_management.student import Student
from student_management.marks import validate_marks, calculate_average
from student_management.storage import save_student, load_students


def read_marks():
    raw = input("Enter marks separated by spaces (e.g. 80 85 90): ")
    marks = [float(m) for m in raw.split()]          # ValueError if not numbers
    if not marks:
        raise ValueError("Enter at least one mark.")
    for m in marks:
        validate_marks(m)
    return marks


def add_student():
    roll_no = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    try:
        marks = read_marks()
    except ValueError as e:
        print("Error:", e)
        return
    if save_student(Student(name, roll_no, marks)):
        print("Student saved successfully!")


def display_students():
    students = load_students()
    if not students:
        print("No student records available.")
    for s in students:
        s.display_details()


def class_summary():
    students = load_students()
    if not students:
        print("No student records available.")
        return
    percentages = [s.calculate_percentage() for s in students]
    print(f"Students: {len(students)}")
    print(f"Class average: {calculate_average(percentages):.2f}")
    topper = max(students, key=lambda s: s.calculate_percentage())
    print(f"Topper: {topper.name} ({topper.calculate_percentage():.2f}%)")


def main():
    while True:
        print("\n1. Add student\n2. Display students\n3. Class summary\n4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            class_summary()
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
