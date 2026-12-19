# Day 43 - A JSON array stores multiple records
import json

students = [
    {"name": "Amit", "marks": 85},
    {"name": "Sneha", "marks": 92},
    {"name": "Ravi", "marks": 76}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r") as file:
    data = json.load(file)

for student in data:
    print(student["name"], student["marks"])
