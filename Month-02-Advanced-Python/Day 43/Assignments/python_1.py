# Python 1: Python dictionary -> JSON string with json.dumps()
import json

student = {
    "name": "Suraj",
    "branch": "Computer Science",
    "semester": 3,
    "cgpa": 8.02
}

json_string = json.dumps(student)
print(json_string)
print(type(json_string))
print(json.dumps(student, indent=4))
