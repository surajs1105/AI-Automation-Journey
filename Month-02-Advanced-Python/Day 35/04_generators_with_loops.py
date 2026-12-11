# Day 35 - Generators with loops

def count_up_to(limit):
    for number in range(1, limit + 1):
        yield number


for value in count_up_to(5):
    print(value)


def even_numbers(limit):
    for number in range(2, limit + 1, 2):
        yield number


for number in even_numbers(20):
    print(number)
