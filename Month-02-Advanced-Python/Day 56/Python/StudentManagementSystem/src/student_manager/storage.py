import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "students.json"


def save_students(students):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    data = []

    for student in students:
        data.append({
            "roll_no": student.roll_no,
            "name": student.name,
            "marks": student.marks
        })

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_students():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        return data

    except json.JSONDecodeError:
        print("Warning: Student data file contains invalid JSON.")
        return []