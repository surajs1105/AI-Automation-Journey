students = [
    {"id": 1, "name": "Amit", "department": "CO"},
    {"id": 2, "name": "Priya", "department": "CO"}
]

def create_student():
    sid = int(input("Enter student ID: "))
    if any(s["id"] == sid for s in students):
        print("ID already exists.")
        return
    students.append({
        "id": sid,
        "name": input("Enter name: "),
        "department": input("Enter department: ")
    })
    print("Student added.")

def read_students():
    if not students:
        print("No records.")
    for student in students:
        print(student)

def update_student():
    sid = int(input("Enter ID to update: "))
    for student in students:
        if student["id"] == sid:
            student["name"] = input("Enter new name: ")
            student["department"] = input("Enter new department: ")
            print("Student updated.")
            return
    print("Student not found.")

def delete_student():
    sid = int(input("Enter ID to delete: "))
    for index, student in enumerate(students):
        if student["id"] == sid:
            del students[index]
            print("Student deleted.")
            return
    print("Student not found.")

while True:
    print("\n1. Create  2. Read  3. Update  4. Delete  5. Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        create_student()
    elif choice == "2":
        read_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
