# Day 24 - __name__ == "__main__"
# Run this file directly -> greet() runs.
# Import it from another file -> greet() does NOT run automatically.

def greet():
    print("Hello, ASCEND 365!")


print("__name__ is:", __name__)

if __name__ == "__main__":
    greet()
