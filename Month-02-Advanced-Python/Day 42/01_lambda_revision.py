# Day 42 - Revision of Day 36: lambda functions
square = lambda x: x * x
print(square(5))

students = [
    ("Amit", 80),
    ("Ravi", 65),
    ("Sneha", 95),
]
students.sort(key=lambda x: x[1])
print(students)

# More lambda uses
print(max(students, key=lambda s: s[1]))
print((lambda a, b: a if a > b else b)(7, 12))
