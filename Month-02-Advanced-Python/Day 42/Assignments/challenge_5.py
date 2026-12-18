# Challenge 5: execution_logger decorator
from functools import wraps


def execution_logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)          # execute the original function
        print("Function finished")
        return result                           # return the original result
    return wrapper


@execution_logger
def multiply(a, b):
    """Multiply two numbers."""
    return a * b


@execution_logger
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print("Result:", multiply(6, 7))
print()
print(greet("Suraj", greeting="Welcome"))
print(multiply.__name__, "|", multiply.__doc__)
