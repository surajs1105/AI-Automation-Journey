# Python 3: Multiple except blocks
def divide(x, y):
    try:
        a = int(x)
        b = int(y)
        return a / b
    except ValueError:
        print("Please enter numeric values.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except TypeError:
        print("Invalid type given.")


print(divide("10", "2"))     # works
print(divide("10", "0"))     # ZeroDivisionError
print(divide("hello", "2"))  # ValueError
print(divide(None, 2))       # TypeError
