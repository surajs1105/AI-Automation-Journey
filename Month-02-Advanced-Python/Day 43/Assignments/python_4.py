# Python 4: Five student records in a JSON file; display those with more than 75 marks
import json

students = [
    {"name": "Amit", "branch": "CSE", "marks": 85},
    {"name": "Rahul", "branch": "IT", "marks": 70},
    {"name": "Sneha", "branch": "CSE", "marks": 92},
    {"name": "Priya", "branch": "ECE", "marks": 75},
    {"name": "Kiran", "branch": "ME", "marks": 78},
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r") as file:
    data = json.load(file)

print("Students scoring more than 75:")
for s in data:
    if s["marks"] > 75:
        print(f"  {s['name']:<6} {s['branch']:<4} {s['marks']}")
# Priya scored exactly 75, so she is NOT included (the test is > 75, not >= 75).
