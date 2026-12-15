# Day 39 - Real-world example: a flexible automation function
def send_notification(message, **options):
    print("Message:", message)
    for key, value in options.items():
        print(key, ":", value)


send_notification(
    "Assignment deadline tomorrow!",
    recipient="Students",
    priority="High",
    channel="WhatsApp"
)

print("---")
send_notification("Server restarted")             # no options needed


# A common pattern: forward options to another function
def log_call(func, *args, **kwargs):
    print(f"Calling {func.__name__} with {args} {kwargs}")
    return func(*args, **kwargs)


print(log_call(pow, 2, 10))
print(log_call(sorted, [3, 1, 2], reverse=True))
