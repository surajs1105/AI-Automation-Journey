# Day 35 - return vs yield
def normal():
    return 100


def generator():
    yield 100


print(normal())                # 100
print(next(generator()))       # 100

# Difference: return ends the function; yield pauses it
def two_values_return():
    return 1
    return 2                   # never reached


def two_values_yield():
    yield 1
    yield 2                    # reached on the next request


print("return :", two_values_return())
print("yield  :", list(two_values_yield()))
