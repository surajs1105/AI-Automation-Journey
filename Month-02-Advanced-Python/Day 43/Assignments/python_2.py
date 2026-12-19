# Python 2: JSON string -> Python dictionary, print name and marks
import json

data = '{"name":"Amit","marks":85}'
student = json.loads(data)

print(student)
print("Name :", student["name"])
print("Marks:", student["marks"])
print(type(student))
