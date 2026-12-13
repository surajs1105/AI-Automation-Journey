# Day 37 - filter(function, iterable): keep elements for which the function returns True
numbers = [1, 2, 3, 4, 5, 6]
even = filter(lambda x: x % 2 == 0, numbers)
print(list(even))                       # [2, 4, 6]

# Students who passed (40 or above)
marks = [25, 45, 67, 30, 80]
passed = list(filter(lambda x: x >= 40, marks))
print(passed)                           # [45, 67, 80]

# filter(None, ...) removes "falsy" values (0, "", None, [])
print(list(filter(None, [0, 1, "", "a", None, [], [2]])))
