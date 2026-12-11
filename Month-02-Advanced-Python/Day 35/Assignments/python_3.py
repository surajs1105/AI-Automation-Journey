# Python 3: Generator calculating squares of numbers from 1 to 10
def squares(limit=10):
    for number in range(1, limit + 1):
        yield number, number * number


for n, sq in squares():
    print(f"{n}^2 = {sq}")

# One-line generator expression version
print(list(x * x for x in range(1, 11)))
