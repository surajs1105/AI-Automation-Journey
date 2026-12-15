# Python 4: unpacking a list with * and returning the sum
def add_three(a, b, c):
    return a + b + c


def total(*numbers):
    return sum(numbers)


numbers = [10, 20, 30]
print("Unpacked into 3 parameters:", add_three(*numbers))
print("Unpacked into *numbers    :", total(*numbers))

more = [5, 15]
print("Two lists unpacked together:", total(*numbers, *more))
print("Tuple unpacking            :", total(*(1, 2, 3, 4)))
print("range unpacking            :", total(*range(1, 6)))
