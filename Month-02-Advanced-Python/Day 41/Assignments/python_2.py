# Python 2: Read the file created in Assignment 1 and display its contents
# (creates the file first if it is missing, so this script runs on its own)
import os

if not os.path.exists("students.txt"):
    with open("students.txt", "w") as f:
        f.write("Amit\nRahul\nSneha\nPriya\nKiran\n")

with open("students.txt", "r") as file:
    content = file.read()
print(content)

print("--- line by line ---")
with open("students.txt", "r") as file:
    for number, line in enumerate(file, start=1):
        print(f"{number}. {line.strip()}")
