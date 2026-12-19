# Day 43 - JSON data types vs Python types
import json

python_data = {
    "string": "Suraj",
    "integer": 24,
    "float": 8.02,
    "boolean_true": True,
    "boolean_false": False,
    "nothing": None,
    "list": [10, 20, 30],
    "dict": {"name": "Suraj"},
}

text = json.dumps(python_data, indent=2)
print(text)
print()
print("Python True  -> JSON", json.dumps(True))
print("Python False -> JSON", json.dumps(False))
print("Python None  -> JSON", json.dumps(None))
print("Python dict  -> JSON object, list -> JSON array")

# Python-only types are not supported directly
print("\ntuple becomes an array:", json.dumps((1, 2, 3)))
for bad in ({1, 2, 3}, lambda x: x):
    try:
        json.dumps(bad)
    except TypeError as e:
        print("TypeError:", e)

print("Round trip changes the tuple into a list:", json.loads(json.dumps((1, 2))))
