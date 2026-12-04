# Day 28 - Exception handling revision: try / except / else / finally / raise
def safe_reciprocal(text):
    try:
        num = int(text)
        result = 100 / num
    except ValueError:
        print("Please enter a valid number")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print("Result:", result)
    finally:
        print("Program finished")


for sample in ("4", "0", "abc"):
    print(f"--- input: {sample!r}")
    safe_reciprocal(sample)


# raise: reject invalid marks manually
def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    return True


for m in (85, 150):
    try:
        validate_marks(m)
        print(m, "is valid")
    except ValueError as e:
        print("Error:", e)


# Custom exception
class InvalidMarksError(Exception):
    pass


try:
    raise InvalidMarksError("Invalid marks entered")
except InvalidMarksError as e:
    print("Custom exception caught:", e)
