# Python 3: subjects via *args and student details via **kwargs
def student_report(*subjects, **details):
    print("Subjects:", ", ".join(subjects) if subjects else "none")
    print("Details :")
    for key, value in details.items():
        print(f"  {key}: {value}")
    print(f"({len(subjects)} subjects, {len(details)} details)\n")


student_report("Python", "DSA", "DBMS", name="Suraj", semester=3, college="D.Y. Patil")
student_report("Maths", name="Priya")
student_report(name="Neha")
