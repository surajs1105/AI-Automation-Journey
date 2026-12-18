# Challenge 4: student_report() - name and branch positional, age/semester/CGPA keyword
def student_report(name, branch, **details):
    print("Student Report")
    print("-" * 25)
    print(f"{'Name':<10}: {name}")
    print(f"{'Branch':<10}: {branch}")
    for key, value in details.items():
        print(f"{key.capitalize():<10}: {value}")


student_report("Suraj", "Computer Science", age=24, semester=3, cgpa=8.02)
print()
student_report("Amit", "IT", age=21)            # extra details are optional
