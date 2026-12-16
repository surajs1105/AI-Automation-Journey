# Python 2: decorator that works with a function taking arguments
from functools import wraps


def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("--- before ---")
        result = func(*args, **kwargs)
        print("--- after ---")
        return result
    return wrapper


@my_decorator
def student(name, branch):
    print(name, branch)


student("Suraj", "CSE")
student(name="Amit", branch="IT")          # keyword arguments work too
