# Python 5: measure_time decorator on a function summing 1..1,000,000
import time
from functools import wraps


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper


@measure_time
def sum_numbers(limit=1_000_000):
    return sum(range(1, limit + 1))


@measure_time
def sum_with_loop(limit=1_000_000):
    total = 0
    for i in range(1, limit + 1):
        total += i
    return total


print("Sum (built-in):", sum_numbers())
print("Sum (loop)    :", sum_with_loop())
print("Formula check :", 1_000_000 * 1_000_001 // 2)
