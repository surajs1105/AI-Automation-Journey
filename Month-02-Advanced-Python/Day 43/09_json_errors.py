# Day 43 - Handling JSON errors
import json
import os

data = '{"name": "Suraj", "age": 24'              # missing closing brace
try:
    student = json.loads(data)
    print(student)
except json.JSONDecodeError as e:
    print("Invalid JSON format")
    print("Details:", e)                           # tells you where the problem is

# File errors
if os.path.exists("student.json"):
    os.remove("student.json")

try:
    with open("student.json", "r") as file:
        student = json.load(file)
except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError:
    print("Invalid JSON file")

with open("student.json", "w") as f:
    f.write("{ broken json ")
try:
    with open("student.json", "r") as file:
        student = json.load(file)
except FileNotFoundError:
    print("File not found")
except json.JSONDecodeError:
    print("Invalid JSON file")
