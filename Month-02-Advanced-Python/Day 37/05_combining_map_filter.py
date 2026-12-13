# Day 37 - Combining filter() and map(): square only the even numbers
numbers = [1, 2, 3, 4, 5, 6]

even = filter(lambda x: x % 2 == 0, numbers)
squares = map(lambda x: x ** 2, even)
print(list(squares))                    # [4, 16, 36]

# The same in one pipeline
print(list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers))))

# List comprehension equivalent (often more readable)
print([x ** 2 for x in numbers if x % 2 == 0])
