# Practical 4: Handle file errors in display_students()
import os


def display_students(filename="students.txt"):
    try:
        with open(filename, "r") as file:
            records = file.readlines()
            if not records:
                print("No student records available.")
            for record in records:
                print(record.strip())
    except FileNotFoundError:
        print("Student records file not found.")
    except OSError:
        print("Unable to read student records.")


# 1. missing file
if os.path.exists("students.txt"):
    os.remove("students.txt")
display_students()

# 2. empty file
open("students.txt", "w").close()
display_students()

# 3. file with records
with open("students.txt", "w") as f:
    f.write("101,Amit,85.0\n102,Rahul,92.0\n")
display_students()
