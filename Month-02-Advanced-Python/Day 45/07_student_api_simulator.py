# Day 45 - Student API simulator (a simulation of resource retrieval, NOT a real HTTP API)
students = [
    {"id": 1, "name": "Amit", "department": "CO"},
    {"id": 2, "name": "Priya", "department": "CO"},
    {"id": 3, "name": "Rohan", "department": "ME"}
]


def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return "Student not found"


print(get_student(2))
print(get_student(9))

# A query-parameter style filter
print([s["name"] for s in students if s["department"] == "CO"])
