# Python 5: Student API simulator - GET (all), GET (one), POST (add)
# Each function returns (status_code, body) like a real REST API would.
students = [
    {"id": 1, "name": "Amit", "department": "CO"},
    {"id": 2, "name": "Priya", "department": "CO"},
    {"id": 3, "name": "Rohan", "department": "ME"},
]


def get_all_students(department=None):                    # GET /students?department=CO
    result = students
    if department:
        result = [s for s in students if s["department"] == department]
    return 200, result


def get_student(student_id):                              # GET /students/<id>
    for student in students:
        if student["id"] == student_id:
            return 200, student
    return 404, {"error": "Student not found"}


def add_student(data):                                    # POST /students
    if not isinstance(data, dict) or not data.get("name") or not data.get("department"):
        return 400, {"error": "name and department are required"}
    new_id = max((s["id"] for s in students), default=0) + 1
    student = {"id": new_id, "name": data["name"], "department": data["department"]}
    students.append(student)
    return 201, student


print("GET  /students          ->", get_all_students())
print("GET  /students?dept=CO  ->", get_all_students("CO"))
print("GET  /students/2        ->", get_student(2))
print("GET  /students/99       ->", get_student(99))
print("POST /students          ->", add_student({"name": "Neha", "department": "IT"}))
print("POST /students (bad)    ->", add_student({"name": "NoDept"}))
print("GET  /students          ->", get_all_students()[1])
