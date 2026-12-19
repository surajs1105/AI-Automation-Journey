# Day 43 - Update JSON data: read -> modify -> write back
import json

with open("student.json", "w") as f:
    json.dump({"name": "Suraj", "age": 24, "branch": "CSE"}, f, indent=4)

with open("student.json", "r") as file:
    student = json.load(file)

student["cgpa"] = 8.5
student["semester"] = 3

with open("student.json", "w") as file:          # "w" rewrites the whole file
    json.dump(student, file, indent=4)

print("Student information updated")
with open("student.json") as f:
    print(f.read())
