# Day 42 - Revision of Day 37: map(), filter(), reduce()
from functools import reduce

numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))             # transform
evens = list(filter(lambda x: x % 2 == 0, numbers))       # select
total = reduce(lambda a, b: a + b, numbers)               # combine

print(squares)
print(evens)
print(total)
