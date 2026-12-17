# Day 41 - Class-based context manager: __enter__() and __exit__()
class MyContext:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")


with MyContext():
    print("Inside context")

print("\n--- what __exit__ receives when an exception happens ---")


class Inspector:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("exc_type :", exc_type)
        print("exc_value:", exc_value)
        return False                      # False/None: the exception continues to propagate


try:
    with Inspector():
        raise ValueError("boom")
except ValueError:
    print("The exception propagated (not suppressed)")


class Suppress:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Cleaning up and suppressing", exc_type.__name__ if exc_type else None)
        return True                       # True suppresses the exception: use carefully!


with Suppress():
    raise KeyError("hidden")
print("Program continues because the exception was suppressed")
