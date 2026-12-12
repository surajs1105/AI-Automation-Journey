# Day 36 - Lambda with max() and min()
students = [
    ("Amit", 75),
    ("Rahul", 90),
    ("Sneha", 85),
]

topper = max(students, key=lambda s: s[1])
print(topper)

lowest = min(students, key=lambda s: s[1])
print(lowest)

longest_name = max(students, key=lambda s: len(s[0]))
print(longest_name)
