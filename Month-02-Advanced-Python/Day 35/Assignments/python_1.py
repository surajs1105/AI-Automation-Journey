# Python 1: Generator producing numbers from 1 to 20
def numbers_1_to_20():
    for number in range(1, 21):
        yield number


for n in numbers_1_to_20():
    print(n, end=" ")
print()
print("Sum:", sum(numbers_1_to_20()))
