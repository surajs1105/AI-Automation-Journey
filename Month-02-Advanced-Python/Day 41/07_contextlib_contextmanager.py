# Day 41 - Context manager from a generator with contextlib.contextmanager
from contextlib import contextmanager


@contextmanager
def my_context():
    print("Starting")
    try:
        yield
    finally:
        print("Cleaning up")


with my_context():
    print("Inside context")

print("\n--- cleanup still runs when an exception occurs ---")
try:
    with my_context():
        print("Inside context")
        raise RuntimeError("failure")
except RuntimeError as e:
    print("Caught:", e)

# yield can hand a value to "as"
@contextmanager
def opened_number(n):
    print("setup")
    yield n * 10
    print("teardown")


with opened_number(4) as value:
    print("value =", value)
