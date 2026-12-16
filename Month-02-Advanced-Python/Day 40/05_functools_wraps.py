# Day 40 - functools.wraps preserves the original function's name and docstring
from functools import wraps


def without_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Executing function")
        return func(*args, **kwargs)
    return wrapper


@without_wraps
def old_total(a, b):
    """Calculate the total of two numbers."""
    return a + b


@my_decorator
def calculate_total(a, b):
    """Calculate the total of two numbers."""
    return a + b


print("Without wraps:", old_total.__name__, "|", old_total.__doc__)
print(calculate_total(10, 20))
print(calculate_total.__name__)
print(calculate_total.__doc__)
