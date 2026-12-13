# Day 37 - map = change, filter = select, reduce = combine
from functools import reduce

data = [1, 2, 3, 4, 5, 6]

mapped = map(lambda x: x * 10, data)                 # iterator, same length as input
filtered = filter(lambda x: x % 2 == 0, data)        # iterator, same or shorter
reduced = reduce(lambda a, b: a + b, data)           # a single value

print("map    :", type(mapped).__name__, "->", list(map(lambda x: x * 10, data)))
print("filter :", type(filtered).__name__, "->", list(filter(lambda x: x % 2 == 0, data)))
print("reduce :", type(reduced).__name__, "->", reduced)
