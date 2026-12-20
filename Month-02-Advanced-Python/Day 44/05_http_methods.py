# Day 44 - HTTP methods and their purposes
methods = {
    "GET":    ("Retrieve data",      "Get student details"),
    "POST":   ("Submit/create data", "Add a student"),
    "PUT":    ("Replace a resource", "Replace a student record"),
    "PATCH":  ("Partially update",   "Update a student's CGPA"),
    "DELETE": ("Remove a resource",  "Delete a student"),
}

print(f"{'Method':<8}{'Purpose':<22}Example")
for method, (purpose, example) in methods.items():
    print(f"{method:<8}{purpose:<22}{example}")

# Student API endpoint examples
endpoint = "https://api.example.com/students"
print("\nGET    ", endpoint)
print("POST   ", endpoint, '  body: {"name": "Suraj", "branch": "CSE"}')
print("PUT    ", endpoint + "/101", "  body: the COMPLETE new record")
print("PATCH  ", endpoint + "/101", '  body: {"cgpa": 8.5} (only the changed field)')
print("DELETE ", endpoint + "/101")
print("\nMethods describe the intended operation; the server must implement them and enforce permissions.")
