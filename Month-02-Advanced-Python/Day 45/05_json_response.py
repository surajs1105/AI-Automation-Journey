# Day 45 - Reading a JSON API response in Python
import json

response_text = """
{
  "id": 101,
  "name": "Rahul",
  "department": "Computer Engineering",
  "semester": 5,
  "status": "Active"
}
"""
student = json.loads(response_text)          # with requests this is response.json()
print(student)
print(f"{student['name']} is in semester {student['semester']} of {student['department']}")

# A list response
users_text = '[{"id": 1, "name": "Amit"}, {"id": 2, "name": "Priya"}]'
for user in json.loads(users_text):
    print(user["id"], user["name"])

# Missing keys: use .get() so one absent field does not crash the program
print(student.get("email", "no email on record"))
