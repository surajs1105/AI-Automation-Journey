# Python 4: Decorator printing "Function Started" and "Function Ended"
def announce(func):
    def wrapper():
        print("Function Started")
        func()
        print("Function Ended")
    return wrapper


@announce
def say_hello():
    print("Hello, ASCEND 365!")


@announce
def count_to_three():
    for i in range(1, 4):
        print(i)


say_hello()
print()
count_to_three()
