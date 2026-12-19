# Python 3: Create college.json, write with json.dump(), read with json.load()
import json

college = {
    "name": "Ashokrao Mane Polytechnic",
    "city": "Kolhapur",
    "established": 1983,
    "departments": ["Computer", "Civil", "Mechanical", "Electrical"],
    "autonomous": False
}

with open("college.json", "w") as file:
    json.dump(college, file, indent=4)
print("college.json written")

with open("college.json", "r") as file:
    data = json.load(file)

print("College    :", data["name"])
print("Departments:", ", ".join(data["departments"]))
print("Autonomous :", data["autonomous"], "(JSON false -> Python False)")
