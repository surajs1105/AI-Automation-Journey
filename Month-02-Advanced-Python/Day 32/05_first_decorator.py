# Day 32 - Your first decorator
def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")
    return wrapper


@my_decorator
def greet():
    print("Hello, welcome to Python!")


greet()

# The @ line is shorthand for:  greet = my_decorator(greet)
def greet2():
    print("Hello")


greet2 = my_decorator(greet2)
greet2()
