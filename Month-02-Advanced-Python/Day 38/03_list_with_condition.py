# Day 38 - List comprehension with a filter:  [expr for item in iterable if condition]
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even = [x for x in numbers if x % 2 == 0]
print(even)

marks = [25, 45, 67, 30, 80, 90]
passed = [m for m in marks if m >= 40]
print(passed)

# Filter AND transform together
print([m + 5 for m in marks if m >= 40])
