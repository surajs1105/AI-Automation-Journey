# Day 43 - json.loads(): JSON string -> Python object
import json

json_data = '{"name": "Suraj", "age": 24, "branch": "CSE"}'
student = json.loads(json_data)

print(student)
print(type(student))
print(student["name"])

# JSON arrays become lists
print(json.loads('[10, 20, 30]'))
# true/false/null become True/False/None
print(json.loads('{"active": true, "deleted": false, "spouse": null}'))
