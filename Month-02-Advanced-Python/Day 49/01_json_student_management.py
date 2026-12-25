import json
student = {"id": 101, "name": "Suraj", "marks": 85}
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(student, f, indent=4)
with open("students.json", "r", encoding="utf-8") as f:
    data = json.load(f)
print(data)
