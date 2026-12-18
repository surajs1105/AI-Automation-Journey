# Challenge 3: Cubes of all odd numbers from 1 to 15 (list comprehension)
cubes = [x ** 3 for x in range(1, 16) if x % 2 != 0]
print(cubes)

# Same thing with range's step
print([x ** 3 for x in range(1, 16, 2)] == cubes)
