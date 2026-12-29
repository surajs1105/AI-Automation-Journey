def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

if __name__ == "__main__":
    print("Addition:", add(12, 4))
    print("Subtraction:", subtract(12, 4))
    print("Multiplication:", multiply(12, 4))
    print("Division:", divide(12, 4))
