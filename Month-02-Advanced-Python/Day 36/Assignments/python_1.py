# Python 1: Lambda function to calculate the cube of a number
cube = lambda n: n ** 3

for n in (2, 3, 5, -2):
    print(f"cube({n}) = {cube(n)}")
