# Day 32 - Real-world AI automation example: execution logging
def log_execution(func):
    def wrapper(*args, **kwargs):
        print("Automation started")
        result = func(*args, **kwargs)
        print("Automation finished")
        return result
    return wrapper


@log_execution
def send_email(receiver):
    print("Email sent to:", receiver)


send_email("student@example.com")
