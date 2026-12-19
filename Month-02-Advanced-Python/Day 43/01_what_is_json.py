# Day 43 - What is JSON? A text format for storing and exchanging data
import json

json_text = """
{
    "name": "Suraj",
    "age": 24,
    "branch": "Computer Science",
    "cgpa": 8.02,
    "is_active": true
}
"""
print(type(json_text).__name__, "- it is just text (a str) until we parse it")

student = json.loads(json_text)            # parse JSON text into a Python dict
print(student)
print(student["name"], "|", student["is_active"], "|", type(student["is_active"]).__name__)
