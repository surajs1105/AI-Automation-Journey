from student_management.student import add_student
from student_management.marks import validate_marks

def main():

    roll, name = add_student()

    try:
        marks = float(input("Enter Marks: "))

        validate_marks(marks)

        with open("students.txt", "a") as file:
            file.write(f"{roll},{name},{marks}\n")

        print("Student saved successfully!")

    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()