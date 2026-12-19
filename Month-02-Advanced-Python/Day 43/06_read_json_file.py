# Day 43 - json.load(): JSON FILE -> Python object
import json

# (create the file first so this script runs on its own)
with open("student.json", "w") as f:
    json.dump({"name": "Suraj", "age": 24, "branch": "CSE", "subjects": ["Python", "DSA", "AI"]}, f)

with open("student.json", "r") as file:
    student = json.load(file)

print(student)
print(student["name"])
print(student["subjects"])
