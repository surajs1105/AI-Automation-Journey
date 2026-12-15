# Day 39 - Parameter ordering: a, b, *args, keyword-only, **kwargs
def example(a, b, *args, **kwargs):
    print("a =", a, "| b =", b, "| args =", args, "| kwargs =", kwargs)


example(1, 2)
example(1, 2, 3, 4, x=5, y=6)


# Keyword-only parameters come AFTER *args
def run(*args, mode="safe", **kwargs):
    print("mode =", mode, "| args =", args, "| kwargs =", kwargs)


run(1, 2)
run(1, 2, mode="fast", debug=True)

# Wrong order is a SyntaxError (shown with compile so the file still runs)
try:
    compile("def bad(**kwargs, *args): pass", "<demo>", "exec")
except SyntaxError as e:
    print("SyntaxError for **kwargs before *args:", e.msg)

# Regular parameters with defaults go before *args... but then defaults can surprise you:
def greet(greeting="Hello", *names):
    for name in names:
        print(f"{greeting}, {name}!")

greet("Hi", "Amit", "Rahul")
