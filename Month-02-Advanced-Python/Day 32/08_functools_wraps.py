# Day 32 - functools.wraps keeps the original function's name and docstring
from functools import wraps


def without_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Executing...")
        return func(*args, **kwargs)
    return wrapper


@without_wraps
def plain():
    """Original docstring."""


@my_decorator
def greet():
    """Display a greeting."""
    print("Hello!")


print("Without wraps:", plain.__name__, "|", plain.__doc__)    # wrapper | None
greet()
print(greet.__name__)
print(greet.__doc__)
