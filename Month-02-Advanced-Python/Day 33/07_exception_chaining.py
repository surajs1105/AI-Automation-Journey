# Day 33 - Exception chaining: raise ... from ...
import traceback


def read_number(text):
    try:
        return int(text)
    except ValueError as error:
        raise RuntimeError("Could not process user input") from error


try:
    read_number("hello")
except RuntimeError as e:
    print("Caught   :", e)
    print("Cause    :", repr(e.__cause__))        # the original ValueError is preserved
    print("\nFull traceback shows both errors:")
    traceback.print_exc()
