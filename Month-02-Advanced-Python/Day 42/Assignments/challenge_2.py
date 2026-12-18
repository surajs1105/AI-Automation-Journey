# Challenge 2: map(), filter() and reduce()
from functools import reduce

numbers = [2, 5, 8, 10, 15, 20]

squares = list(map(lambda x: x ** 2, numbers))
greater_than_10 = list(filter(lambda x: x > 10, numbers))
total = reduce(lambda a, b: a + b, numbers)

print("Squares        :", squares)
print("Greater than 10:", greater_than_10)
print("Sum            :", total)
