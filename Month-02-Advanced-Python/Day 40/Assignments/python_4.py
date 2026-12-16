# Python 4: decorator that preserves the return value of a multiplication function
from functools import wraps


def show_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print("Function finished")
        return result                      # IMPORTANT: hand the original result back
    return wrapper


@show_result
def multiply(a, b):
    return a * b


answer = multiply(6, 7)
print("Returned value:", answer)
print("Can be used further:", answer + 8)
