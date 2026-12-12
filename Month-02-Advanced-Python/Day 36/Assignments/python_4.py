# Python 4: map() with lambda - square of every number
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = list(map(lambda x: x * x, numbers))
print("Numbers:", numbers)
print("Squares:", squares)
