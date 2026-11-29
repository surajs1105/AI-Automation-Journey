# Practical 3: Handle invalid marks in add_student()
class InvalidMarksError(Exception):
    pass


def add_student(roll, name, marks):
    try:
        marks = float(marks)                       # ValueError if "hello"
        if marks < 0 or marks > 100:
            raise InvalidMarksError("Marks must be between 0 and 100.")
        with open("students.txt", "a") as file:
            file.write(f"{roll},{name},{marks}\n")
        print(f"Saved: {roll}, {name}, {marks}")
    except ValueError:
        print(f"Error: marks '{marks}' is not a number.")
    except InvalidMarksError as e:
        print("Error:", e)
    except OSError:
        print("Unable to save the student record.")


add_student(101, "Amit", 85)       # valid
add_student(102, "Rahul", -10)     # below range
add_student(103, "Sneha", 150)     # above range
add_student(104, "Priya", "hello") # not a number
