# Python 2: filter() - numbers greater than 50
numbers = [12, 55, 67, 23, 89, 40]
greater = list(filter(lambda x: x > 50, numbers))

print("Numbers        :", numbers)
print("Greater than 50:", greater)
