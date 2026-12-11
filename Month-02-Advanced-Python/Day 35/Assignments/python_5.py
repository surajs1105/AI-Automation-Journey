# Python 5: Student Marks Generator - one student's name and marks at a time
students = {
    "Amit": [80, 85, 90],
    "Rahul": [70, 65, 78],
    "Sneha": [95, 98, 92],
    "Priya": [88, 90, 84],
}


def student_marks(records):
    for name, marks in records.items():
        average = sum(marks) / len(marks)
        yield name, marks, average


gen = student_marks(students)
print("First :", next(gen))
print("Second:", next(gen))
print("Remaining:")
for name, marks, average in gen:
    print(f"  {name:<6} {marks} average = {average:.2f}")

# Filtering lazily with a generator expression
print("Toppers (>= 90 avg):", [n for n, m, a in student_marks(students) if a >= 90])
