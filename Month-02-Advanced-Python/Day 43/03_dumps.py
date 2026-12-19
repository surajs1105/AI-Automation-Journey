# Day 43 - json.dumps(): Python object -> JSON string
import json

student = {
    "name": "Suraj",
    "age": 24,
    "branch": "CSE",
    "cgpa": 8.02
}

json_data = json.dumps(student)
print(json_data)
print(type(json_data))

# Pretty printing and sorted keys
print(json.dumps(student, indent=4))
print(json.dumps(student, sort_keys=True))
