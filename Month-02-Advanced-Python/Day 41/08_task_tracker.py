# Day 41 - Practical example: execution tracker
from contextlib import contextmanager
import time


@contextmanager
def task_tracker(task_name):
    print(f"Starting: {task_name}")
    start = time.perf_counter()
    try:
        yield
    finally:
        end = time.perf_counter()
        print(f"Finished: {task_name}")
        print("Time taken:", round(end - start, 4), "seconds")


with task_tracker("Student Data Processing"):
    total = sum(range(1000000))
    print("Total:", total)
