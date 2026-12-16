# Day 40 - The @ decorator syntax
def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")
    return wrapper


@my_decorator                      # exactly the same as: greet = my_decorator(greet)
def greet():
    print("Hello, students!")


greet()
