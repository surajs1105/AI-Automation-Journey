# Python 1: try-except to handle division by zero
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: cannot divide by zero.")
        return None


print(safe_divide(10, 2))
print(safe_divide(10, 0))
