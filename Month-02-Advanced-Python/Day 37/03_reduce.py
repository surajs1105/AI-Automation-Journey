# Day 37 - reduce(function, iterable): combine all elements into a single value
from functools import reduce

numbers = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, numbers)
print(total)                            # 15

# Step by step: 1+2=3 -> 3+3=6 -> 6+4=10 -> 10+5=15
steps = []
reduce(lambda a, b: (steps.append(f"{a}+{b}={a + b}"), a + b)[1], numbers)
print(" -> ".join(steps))

# Product
product = reduce(lambda a, b: a * b, [2, 3, 4])
print(product)                          # 24

# An initial value is useful (and safe for empty lists)
print(reduce(lambda a, b: a + b, [], 0))
print(reduce(lambda a, b: a + b, [1, 2, 3], 100))   # starts from 100 -> 106

# Maximum with reduce
print(reduce(lambda a, b: a if a > b else b, [4, 9, 2, 7]))
