# Python 5: Raise ValueError for marks outside 0-100
def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    return marks


for m in (85, -10, 150, 100, 0):
    try:
        print("Valid marks:", validate_marks(m))
    except ValueError as e:
        print(f"Error for {m}:", e)
