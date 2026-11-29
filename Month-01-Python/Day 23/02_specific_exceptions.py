# Day 23 - Handling specific exceptions (preferred over a bare except)

# ValueError from invalid input
try:
    age = int(input("Enter your age: "))
    print("Your age:", age)
except ValueError:
    print("Please enter a valid number.")

# Quick tour of common built-in exceptions
def show(label, func):
    try:
        func()
    except Exception as e:
        print(f"{label:<18} -> {type(e).__name__}: {e}")

show("ZeroDivisionError", lambda: 10 / 0)
show("ValueError", lambda: int("hello"))
show("TypeError", lambda: "5" + 5)
show("IndexError", lambda: [1, 2, 3][10])
show("KeyError", lambda: {"a": 1}["b"])
show("FileNotFoundError", lambda: open("no_such_file.txt"))
show("NameError", lambda: undefined_variable)
