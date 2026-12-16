# Day 40 - Example C: access-checking decorator
from functools import wraps


def admin_only(func):
    @wraps(func)
    def wrapper(role):
        if role == "admin":
            return func(role)
        print("Access Denied!")
    return wrapper


@admin_only
def delete_record(role):
    print("Record deleted successfully")


delete_record("admin")
delete_record("student")

# This is only a demonstration: real systems need proper authentication and permissions.
