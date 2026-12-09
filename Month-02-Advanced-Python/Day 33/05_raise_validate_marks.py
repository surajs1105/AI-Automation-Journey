# Day 33 - raise: generate an exception deliberately
def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    return "Valid marks"


print(validate_marks(85))

try:
    print(validate_marks(120))          # the lesson shows this line raising ValueError
except ValueError as e:
    print("ValueError:", e)
