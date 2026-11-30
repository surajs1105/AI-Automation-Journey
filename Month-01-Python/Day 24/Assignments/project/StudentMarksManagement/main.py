# Project: Student Marks Management System (modular version)
# Run from the StudentMarksManagement folder:  python main.py
from student_management.student import add_student, display_students, load_marks
from student_management.marks import validate_marks, calculate_average


def save_student():
    roll, name = add_student()
    try:
        marks = float(input("Enter Marks: "))
        validate_marks(marks)
        with open("students.txt", "a") as file:
            file.write(f"{roll},{name},{marks}\n")
        print("Student saved successfully!")
    except ValueError as e:
        print("Error:", e)
    except OSError:
        print("Unable to save the student record.")


def main():
    while True:
        print("\n1. Add student\n2. Display students\n3. Class average\n4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            save_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            print("Average marks:", calculate_average(load_marks()))
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
