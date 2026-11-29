# Day 23 - Project: Student Marks Management System with validation + error handling
# Test with marks: 85, -10, 150, hello, and display with/without students.txt.

def add_student():
    try:
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))      # ValueError if not a number

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")

        with open("students.txt", "a") as file:
            file.write(f"{roll},{name},{marks}\n")

        print("Student record saved successfully!")

    except ValueError as e:
        print("Error:", e)
    except OSError:
        print("Unable to save the student record.")


def display_students():
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()
            if not records:
                print("No student records available.")
            for record in records:
                print(record.strip())
    except FileNotFoundError:
        print("Student records file not found.")
    except OSError:
        print("Unable to read student records.")


def main():
    while True:
        print("\n1. Add student\n2. Display students\n3. Exit")
        choice = input("Choose: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
