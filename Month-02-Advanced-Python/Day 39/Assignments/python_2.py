# Python 2: student_details(**kwargs) displays student information
def student_details(**kwargs):
    if not kwargs:
        print("No details given")
        return
    print("Student Details")
    print("-" * 20)
    for key, value in kwargs.items():
        print(f"{key.capitalize():<10}: {value}")


student_details(name="Suraj", age=24, branch="Computer Engineering", marks=85)
print()
student_details(name="Amit", city="Pune")
print()
student_details()
