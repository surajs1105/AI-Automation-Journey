# Python 1: Handle ZeroDivisionError
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: cannot divide by zero")
        return None


print(divide(10, 2))
print(divide(10, 0))
print(divide(0, 5))
