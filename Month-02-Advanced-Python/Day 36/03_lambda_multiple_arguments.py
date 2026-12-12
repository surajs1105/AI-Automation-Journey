# Day 36 - Lambda with multiple arguments
add = lambda a, b: a + b
print(add(10, 20))

calculate = lambda a, b: a * b
print(calculate(5, 4))

# Default argument values work too
power = lambda base, exp=2: base ** exp
print(power(5), power(2, 10))
