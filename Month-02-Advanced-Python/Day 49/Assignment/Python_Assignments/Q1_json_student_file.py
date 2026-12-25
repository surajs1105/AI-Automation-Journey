import json
student = {"id": 101, "name": "Asha", "marks": 88}
with open("student.json", "w", encoding="utf-8") as f: json.dump(student, f, indent=4)
with open("student.json", "r", encoding="utf-8") as f: print(json.load(f))
