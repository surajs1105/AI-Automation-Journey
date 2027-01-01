from student_manager import (
    Student,
    add_student,
    display_students,
    calculate_average,
    search_student,
    update_student,
    delete_student
)


def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Class Average")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

          try:
            roll_no = int(input("Enter Roll Number: "))
            name = input("Enter Student Name: ")
            marks = float(input("Enter Marks: "))

            student = Student(roll_no, name, marks)

            if add_student(student):
                print("Student added successfully!")
            else:
                print("Invalid details or duplicate roll number!")

          except ValueError:
            print("Please enter valid numeric values.")
        elif choice == "2":

            records = display_students()

            if not records:
                print("No student records found.")
            else:
                print("\n--- Student Records ---")
                for record in records:
                    print(record)

        elif choice == "3":

            roll_no = int(input("Enter Roll Number to Search: "))
            student = search_student(roll_no)

            if student:
                print("Student Found:", student.display())
            else:
                print("Student not found.")

        elif choice == "4":

            try:
                roll_no = int(input("Enter Roll Number to Update: "))
                name = input("Enter New Name: ")
                marks = float(input("Enter New Marks: "))

                if update_student(roll_no, name, marks):
                    print("Student updated successfully!")
                else:
                    print("Student not found or invalid details!")

            except ValueError:
                print("Please enter valid numeric values.")

        elif choice == "5":

            roll_no = int(input("Enter Roll Number to Delete: "))

            if delete_student(roll_no):
                print("Student deleted successfully!")
            else:
                print("Student not found.")

        elif choice == "6":

            average = calculate_average()
            print(f"Class Average: {average:.2f}")

        elif choice == "7":

            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()