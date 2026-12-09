# Day 33 - What is an exception? A tour of common exceptions
# Without handling, 10 / 0 would stop the program with ZeroDivisionError.

def show(label, func):
    try:
        func()
    except Exception as e:
        print(f"{label:<18} -> {type(e).__name__}: {e}")


class Demo:
    pass


show("ZeroDivisionError", lambda: 10 / 0)
show("ValueError", lambda: int("hello"))
show("TypeError", lambda: "5" + 5)
show("IndexError", lambda: [10, 20, 30][5])
show("KeyError", lambda: {"a": 1}["b"])
show("FileNotFoundError", lambda: open("no_such_file.txt"))
show("NameError", lambda: undefined_variable)
show("AttributeError", lambda: Demo().missing)
