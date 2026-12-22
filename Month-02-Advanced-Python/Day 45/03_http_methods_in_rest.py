# Day 45 - HTTP methods in a REST API (CRUD)
operations = [
    ("GET",    "Read data",        "Get all students",       "GET /students"),
    ("POST",   "Create data",      "Add a student",          "POST /students"),
    ("PUT",    "Replace data",     "Replace student details", "PUT /students/101"),
    ("PATCH",  "Partially update", "Update student email",   "PATCH /students/101"),
    ("DELETE", "Delete data",      "Remove a student",       "DELETE /students/101"),
]
print(f"{'Method':<8}{'Operation':<18}{'Example':<25}Request")
for method, op, example, request in operations:
    print(f"{method:<8}{op:<18}{example:<25}{request}")

print("\nCRUD mapping: Create=POST | Read=GET | Update=PUT/PATCH | Delete=DELETE")
print("PUT sends the COMPLETE record; PATCH sends only the fields that change.")
