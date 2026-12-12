# Day 36 - Normal function vs lambda function
def square_def(number):
    return number * number


print(square_def(5))

square = lambda number: number * number     # lambda arguments: expression
print(square(5))

# A lambda needs no name - it can be used directly
print((lambda x: x + 1)(9))
