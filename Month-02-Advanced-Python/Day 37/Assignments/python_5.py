# Python 5: filter() + map() - squares of the even numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even = filter(lambda x: x % 2 == 0, numbers)       # select
squares = map(lambda x: x ** 2, even)               # transform

print("Numbers:", numbers)
print("Squares of even numbers:", list(squares))
