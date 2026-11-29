# Day 23 - Custom exceptions (must inherit from Exception)
class InvalidMarksError(Exception):
    pass


marks = 120

try:
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Invalid marks entered")
except InvalidMarksError as e:
    print(e)
