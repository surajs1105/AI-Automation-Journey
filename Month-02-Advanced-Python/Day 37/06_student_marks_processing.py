# Day 37 - Mini practical: student marks processing
from functools import reduce

marks = [35, 45, 60, 75, 90]

# Select students who passed
passed = list(filter(lambda x: x >= 40, marks))

# Add 5 grace marks
updated = list(map(lambda x: x + 5, passed))

# Calculate total updated marks
total = reduce(lambda a, b: a + b, updated)

print("Passed:", passed)
print("Updated:", updated)
print("Total:", total)
