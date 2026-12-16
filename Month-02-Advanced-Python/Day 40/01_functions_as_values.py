# Day 40 - In Python, a function is a value: it can be assigned, passed and returned
def greet():
    print("Hello, Suraj!")


message = greet           # no parentheses: we assign the function itself, not its result
message()                 # same function, called through another name
print(message is greet)   # True


def run(func):            # functions can be passed as arguments...
    func()


run(greet)


def make_greeter():       # ...and returned from other functions
    def inner():
        print("Hello from inner!")
    return inner


make_greeter()()
