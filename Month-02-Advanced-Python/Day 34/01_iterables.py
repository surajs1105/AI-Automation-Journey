# Day 34 - What is an iterable? Anything a for loop can go through
students = ["Amit", "Rahul", "Sneha"]
for student in students:
    print(student)

# Other iterables
for ch in "abc":
    print(ch, end=" ")
print()
for item in (1, 2, 3):
    print(item, end=" ")
print()
for key in {"name": "Amit", "marks": 85}:          # a dict iterates over its keys
    print(key, end=" ")
print()
for x in {10, 20, 30}:                              # set: order not guaranteed
    print(x, end=" ")
print()

# How to check: an iterable has __iter__()
for obj in ([1], (1,), "a", {1: 2}, {1}, 5):
    print(f"{type(obj).__name__:<6} iterable? {hasattr(obj, '__iter__')}")
