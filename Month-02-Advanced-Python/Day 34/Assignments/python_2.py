# Python 2: Use next() to print the first three elements
numbers = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
it = iter(numbers)

print(next(it))
print(next(it))
print(next(it))
print("Remaining elements:", list(it))      # the iterator continues from element 4
