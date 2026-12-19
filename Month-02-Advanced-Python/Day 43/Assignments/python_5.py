# Python 5: Improved Student JSON Manager - add, display, search by name, error handling
import json

FILE_NAME = "students.json"


def load_students():
    """Return the list of students, or None if the file is invalid."""
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []                              # no file yet = no students
    except json.JSONDecodeError:
        print("Invalid JSON file")
        return None
    if not isinstance(data, list):
        print("Invalid data: the file must contain a JSON array")
        return None
    return data


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(name, branch, marks):
    students = load_students()
    if students is None:
        return
    if not isinstance(marks, (int, float)) or not 0 <= marks <= 100:
        print("Marks must be a number between 0 and 100")
        return
    students.append({"name": name, "branch": branch, "marks": marks})
    save_students(students)
    print("Student added successfully")


def display_students():
    students = load_students()
    if students is None:
        return
    if not students:
        print("No student records found")
        return
    print(f"{'Name':<10}{'Branch':<8}{'Marks'}")
    for s in students:
        print(f"{s['name']:<10}{s['branch']:<8}{s['marks']}")


def search_student(name):
    students = load_students()
    if students is None:
        return
    matches = [s for s in students if s["name"].lower() == name.lower()]
    if matches:
        for s in matches:
            print("Found:", s)
    else:
        print(f"No student named '{name}'")


def main():
    while True:
        print("\n1. Add student\n2. Display students\n3. Search by name\n4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            name = input("Name: ")
            branch = input("Branch: ")
            try:
                marks = float(input("Marks: "))
            except ValueError:
                print("Marks must be a number")
                continue
            add_student(name, branch, marks)
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student(input("Name to search: "))
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
