# Day 41 - Even when an exception occurs, with still closes the file
try:
    with open("student.txt", "w") as file:
        file.write("Student information")
        raise ValueError("Something went wrong")
    print("Completed")                                  # never printed
except ValueError as e:
    print("Caught:", e)

print("File closed after the exception?", file.closed)  # True
with open("student.txt") as f:
    print("Content written before the error:", f.read())
