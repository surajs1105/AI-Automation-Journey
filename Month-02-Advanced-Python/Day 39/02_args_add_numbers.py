# Day 39 - *args collects any number of positional arguments into a TUPLE
def add_numbers(*args):
    total = 0
    for num in args:
        total += num
    return total


print(add_numbers(10, 20))
print(add_numbers(10, 20, 30))
print(add_numbers(10, 20, 30, 40, 50))
print(add_numbers())                    # zero arguments is fine -> 0


def show(*args):
    print(args, type(args).__name__)


show(10, 20, 30)                        # (10, 20, 30) tuple
