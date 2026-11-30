# Practical 4: demonstrate __name__ == "__main__"
def greet():
    print("Hello, ASCEND 365!")


print("greeter.py: __name__ =", __name__)

if __name__ == "__main__":
    print("Running greeter.py directly -> calling greet()")
    greet()
