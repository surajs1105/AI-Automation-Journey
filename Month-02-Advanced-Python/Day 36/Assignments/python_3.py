# Python 3: sorted() with lambda - student records by marks, descending
students = [
    ("Amit", 75),
    ("Rahul", 90),
    ("Sneha", 85),
    ("Priya", 65),
    ("Kiran", 78),
]

ranked = sorted(students, key=lambda s: s[1], reverse=True)

print("Rank list (highest first):")
for rank, (name, marks) in enumerate(ranked, start=1):
    print(f"{rank}. {name:<6} {marks}")
