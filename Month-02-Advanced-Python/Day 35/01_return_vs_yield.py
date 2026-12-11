# Day 35 - Normal function (return) vs generator function (yield)

def get_numbers_list():
    return [1, 2, 3, 4, 5]                # builds and returns the complete list


result = get_numbers_list()
print(result)


def get_numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5


gen = get_numbers()
print(gen)                                # <generator object get_numbers at ...> (body not run yet)

for number in get_numbers():
    print(number)
