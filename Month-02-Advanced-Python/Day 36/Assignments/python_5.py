# Python 5: filter() with lambda - numbers greater than 50
numbers = [12, 55, 7, 89, 50, 51, 34, 100, 49, 76]

greater_than_50 = list(filter(lambda x: x > 50, numbers))
print("Numbers          :", numbers)
print("Greater than 50  :", greater_than_50)
print("50 is excluded because the test is '> 50', not '>= 50'.")
