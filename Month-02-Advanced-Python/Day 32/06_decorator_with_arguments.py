# Day 32 - Decorator that supports arguments (*args, **kwargs) and returns the result
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function is starting")
        result = func(*args, **kwargs)
        print("Function is completed")
        return result                       # preserve the original return value
    return wrapper


@my_decorator
def add(a, b):
    return a + b


answer = add(10, 20)
print("Result:", answer)

print("Keyword args:", add(a=1, b=2))
