# Day 38 - Practical example: student result management
students = {
    "Suraj": 85,
    "Rahul": 35,
    "Amit": 92,
    "Priya": 76,
    "Neha": 28,
}

# Select passed students
passed = {
    name: marks
    for name, marks in students.items()
    if marks >= 40
}

# Add grace marks to passed students
updated = {
    name: marks + 5
    for name, marks in passed.items()
}

# Extract unique marks
unique_marks = {marks for marks in students.values()}

print("Passed:", passed)
print("Updated:", updated)
print("Unique marks:", unique_marks)
