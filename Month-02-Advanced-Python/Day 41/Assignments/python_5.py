# Python 5: task_tracker() context manager built with contextlib.contextmanager
from contextlib import contextmanager
import time


@contextmanager
def task_tracker(task_name):
    print(f"Starting task: {task_name}")
    start = time.perf_counter()
    try:
        yield
    finally:                                   # runs even if the task fails
        elapsed = time.perf_counter() - start
        print(f"Cleanup done for: {task_name} ({elapsed:.4f} seconds)")


with task_tracker("Calculate total"):
    total = sum(range(1, 1_000_001))
    print("Task result:", total)

print()
try:
    with task_tracker("Failing task"):
        print("Working...")
        raise ValueError("task failed")
except ValueError as e:
    print("Error after cleanup:", e)
