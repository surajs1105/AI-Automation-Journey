from student_manager import Student, add_student, display_students, calculate_average


def main() -> None:
    add_student(Student(1, "Aarav", 85))
    add_student(Student(2, "Isha", 92))

    print("STUDENT RECORDS")
    for record in display_students():
        print(record)
    print(f"Class Average: {calculate_average():.2f}")


if __name__ == "__main__":
    main()
