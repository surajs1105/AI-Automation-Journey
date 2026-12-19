# Day 43 - json.dump(): Python object -> JSON FILE
import json

student = {
    "name": "Suraj",
    "age": 24,
    "branch": "CSE",
    "subjects": ["Python", "DSA", "AI"]
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully")
with open("student.json") as f:
    print(f.read())

# Remember the 's': dumps/loads work with strings; dump/load work with file objects.
