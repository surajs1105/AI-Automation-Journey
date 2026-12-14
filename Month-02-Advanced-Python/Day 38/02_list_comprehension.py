# Day 38 - List comprehension:  [expression for item in iterable]
numbers = [2, 4, 6, 8]
result = [x ** 2 for x in numbers]
print(result)

names = ["suraj", "rahul", "amit"]
upper_names = [name.upper() for name in names]
print(upper_names)

# Any iterable works
print([ch for ch in "abc"])
print([i * 2 for i in range(5)])
