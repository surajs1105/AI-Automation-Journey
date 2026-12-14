# Python 5: Students who scored 40 or above, with 5 grace marks added
students = {
    "Suraj": 85,
    "Rahul": 32,
    "Amit": 92,
    "Priya": 40,
    "Neha": 28,
}

passed_with_grace = {name: marks + 5 for name, marks in students.items() if marks >= 40}

print("Original :", students)
print("Result   :", passed_with_grace)
print("Excluded :", [n for n in students if n not in passed_with_grace])
# Priya scored exactly 40, so she is included (>= 40).
