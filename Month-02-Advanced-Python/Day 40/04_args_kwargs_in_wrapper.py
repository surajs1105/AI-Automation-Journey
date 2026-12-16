# Day 40 - Why the wrapper needs *args and **kwargs, and why it must return the result

# 1. A wrapper with no parameters breaks when the original needs arguments
def simple_decorator(func):
    def wrapper():
        func()
    return wrapper


@simple_decorator
def greet(name):
    print("Hello", name)


try:
    greet("Suraj")
except TypeError as e:
    print("TypeError:", e)


# 2. The improved decorator
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function is starting")
        result = func(*args, **kwargs)
        print("Function has finished")
        return result                 # without this line the caller would get None
    return wrapper


@my_decorator
def add(a, b):
    return a + b


answer = add(10, 20)
print("Result:", answer)

@my_decorator
def student(name, branch="CSE"):
    print(name, branch)

student("Suraj")
student("Amit", branch="IT")          # keyword arguments work too
