# Python 1: List of 10 numbers converted into an iterator using iter()
numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
it = iter(numbers)

print("List    :", numbers)
print("Iterator:", it)
print("Type    :", type(it).__name__)
