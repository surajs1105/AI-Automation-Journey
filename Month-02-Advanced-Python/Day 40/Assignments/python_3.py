# Python 3: logging decorator - prints the function name before and after execution
from functools import wraps


def log_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Before: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"After : {func.__name__}")
        return result
    return wrapper


@log_function
def send_email(to):
    print("Email sent to", to)


@log_function
def backup_data():
    print("Backup complete")


send_email("student@example.com")
print()
backup_data()
