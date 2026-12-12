# Day 36 - Lambda as the key for sorting
students = [
    ("Amit", 75),
    ("Rahul", 90),
    ("Sneha", 85),
    ("Priya", 65),
]

students.sort(key=lambda student: student[1])             # ascending by marks
print(students)

students.sort(key=lambda student: student[1], reverse=True)
print(students)

# sorted() returns a new list and leaves the original alone
by_name = sorted(students, key=lambda s: s[0])
print(by_name)
print(students)                                           # unchanged
