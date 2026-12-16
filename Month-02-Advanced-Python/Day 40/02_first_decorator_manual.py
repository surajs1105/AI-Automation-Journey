# Day 40 - Your first decorator, WITHOUT the @ syntax
def my_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")
    return wrapper


def greet():
    print("Hello, students!")


result = my_decorator(greet)       # 1-3. greet goes in, wrapper comes out
result()                           # 5. run the wrapper

# greet itself is unchanged
greet()
