# Day 40 - Example B: execution time decorator
import time
from functools import wraps


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print("Execution time:", end - start, "seconds")
        return result
    return wrapper


@measure_time
def calculate():
    total = sum(range(1000000))
    return total


print(calculate())            # the time depends on your computer
