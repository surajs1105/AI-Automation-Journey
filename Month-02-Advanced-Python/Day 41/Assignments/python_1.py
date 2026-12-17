# Python 1: Create students.txt using with open() and write five student names
names = ["Amit", "Rahul", "Sneha", "Priya", "Kiran"]

with open("students.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

print("students.txt created with", len(names), "names")
