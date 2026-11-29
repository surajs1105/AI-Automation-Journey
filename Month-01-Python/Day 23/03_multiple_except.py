# Day 23 - Multiple except blocks
# Try: 10 and 2 | 10 and 0 | hello and 2
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result:", result)
except ValueError:
    print("Please enter numeric values.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
