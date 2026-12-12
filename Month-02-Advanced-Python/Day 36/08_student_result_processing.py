# Day 36 - Real-world example: student result processing
students = [
    ("Amit", 75),
    ("Rahul", 90),
    ("Sneha", 35),
    ("Priya", 65),
]

# 1. Pass or fail
results = list(
    map(
        lambda s: (s[0], "Pass" if s[1] >= 40 else "Fail"),
        students
    )
)
print("Results:", results)

# 2. Rank list
ranked = sorted(
    students,
    key=lambda s: s[1],
    reverse=True
)
print("Rank List:", ranked)

# 3. Topper
print("Topper:", max(students, key=lambda s: s[1]))
