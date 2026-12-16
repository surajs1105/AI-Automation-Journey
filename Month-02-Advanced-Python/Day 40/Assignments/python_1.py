# Python 1: welcome_decorator prints "Welcome to Python!" before the original function
from functools import wraps


def welcome_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Welcome to Python!")
        return func(*args, **kwargs)
    return wrapper


@welcome_decorator
def start_lesson():
    print("Today we learn decorators.")


@welcome_decorator
def greet(name):
    print("Hello,", name)


start_lesson()
print()
greet("Suraj")
