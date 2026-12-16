# Day 40 - Example A: logging decorator
from functools import wraps


def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Executing: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Completed: {func.__name__}")
        return result
    return wrapper


@log_execution
def send_email():
    print("Email sent successfully")


send_email()
