# Day 42 - Revision of Day 40: decorators
from functools import wraps


def log_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting function")
        result = func(*args, **kwargs)
        print("Function completed")
        return result
    return wrapper


@log_function                      # shorthand for: add = log_function(add)
def add(a, b):
    return a + b


print(add(10, 20))
print(add.__name__)                # 'add' (preserved by @wraps)
