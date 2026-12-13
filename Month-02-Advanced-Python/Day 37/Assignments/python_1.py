# Python 1: map() + lambda - cube of every number
numbers = [2, 3, 4, 5]
cubes = list(map(lambda x: x ** 3, numbers))

print("Numbers:", numbers)
print("Cubes  :", cubes)
