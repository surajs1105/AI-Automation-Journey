# Day 39 - Using *args and **kwargs together (*args must come BEFORE **kwargs)
def student_report(*subjects, **details):
    print("Subjects:")
    for subject in subjects:
        print("-", subject)

    print("\nStudent Details:")
    for key, value in details.items():
        print(key, ":", value)


student_report(
    "Python",
    "DSA",
    "DBMS",
    name="Suraj",
    semester=3,
    college="D.Y. Patil"
)
