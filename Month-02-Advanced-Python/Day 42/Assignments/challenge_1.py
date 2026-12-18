# Challenge 1: Lambda and sorting - marks in descending order
students = [
    ("Amit", 75),
    ("Sneha", 92),
    ("Ravi", 68),
    ("Priya", 85),
]

ranked = sorted(students, key=lambda s: s[1], reverse=True)
print(ranked)
print("Order:", ", ".join(name for name, _ in ranked))      # Sneha, Priya, Amit, Ravi
