# Day 39 - Why do we need *args? A fixed-parameter function is not flexible
def add(a, b):
    return a + b


print(add(10, 20))

try:
    print(add(10, 20, 30))              # TypeError: takes 2 positional arguments but 3 were given
except TypeError as e:
    print("TypeError:", e)
