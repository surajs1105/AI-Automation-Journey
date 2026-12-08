# Python 5: Decorator that accepts function arguments and preserves the return value
from functools import wraps


def log_call(func):
    @wraps(func)                                   # keep the original name and docstring
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result                              # preserve the return value
    return wrapper


@log_call
def add(a, b):
    """Add two numbers."""
    return a + b


@log_call
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


total = add(10, 20)
print("Stored result:", total)
print()
message = greet("Suraj", greeting="Welcome")
print("Stored result:", message)
print()
print(add.__name__, "|", add.__doc__)             # metadata preserved by wraps
