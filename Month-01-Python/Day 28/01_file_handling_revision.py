# Day 28 - File handling revision
import os

NAME = "revision_students.txt"

# "w" creates/overwrites
with open(NAME, "w") as file:
    file.write("Rahul,101,85\n")
    file.write("Priya,102,90\n")

# "r" reads
with open(NAME, "r") as file:
    data = file.read()
    print(data)

# "a" appends without deleting
with open(NAME, "a") as file:
    file.write("Amit,103,78\n")

# line by line
with open(NAME, "r") as file:
    for line in file:
        name, roll, marks = line.strip().split(",")
        print(f"{roll}: {name} scored {marks}")

# "x" fails if the file exists
try:
    with open(NAME, "x") as file:
        pass
except FileExistsError:
    print("'x' mode: FileExistsError (file already exists)")

os.remove(NAME)       # clean up
