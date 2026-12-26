def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

operations = {
    "1": ("+", add),
    "2": ("-", subtract),
    "3": ("*", multiply),
    "4": ("/", divide),
}

while True:
    print("\nSelect operation:")
    print("1. Add  2. Subtract  3. Multiply  4. Divide  5. Exit")
    choice = input("Enter choice (1-5): ").strip()

    if choice == "5":
        break

    if choice not in operations:
        print("Invalid choice.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Please enter valid numbers.")
        continue

    symbol, func = operations[choice]
    result = func(num1, num2)
    print(f"{num1} {symbol} {num2} = {result}")
