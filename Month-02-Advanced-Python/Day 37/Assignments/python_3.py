# Python 3: reduce() - product of the numbers
from functools import reduce

numbers = [2, 3, 4, 5]
product = reduce(lambda a, b: a * b, numbers)

print("Numbers:", numbers)
print("Product:", product)             # 2*3=6 -> 6*4=24 -> 24*5=120
