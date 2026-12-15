# Day 39 - * and ** also UNPACK collections when CALLING a function
def add(a, b, c):
    return a + b + c


numbers = [10, 20, 30]
print(add(*numbers))                    # same as add(10, 20, 30)
print(add(*(1, 2, 3)))                  # works with tuples too


def student(name, age):
    print(name, age)


details = {
    "name": "Suraj",
    "age": 24
}
student(**details)                      # same as student(name="Suraj", age=24)

# Combine both, and merge collections
first, second = [1, 2], [3, 4]
print([*first, *second])                # [1, 2, 3, 4]
print({**{"a": 1}, **{"b": 2}})         # {'a': 1, 'b': 2}

# The dictionary keys must match the parameter names
try:
    student(**{"name": "Amit", "city": "Pune"})
except TypeError as e:
    print("TypeError:", e)
