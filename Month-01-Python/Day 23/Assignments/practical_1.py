# Practical 1: Custom InvalidMarksError exception
class InvalidMarksError(Exception):
    """Raised when marks are outside the range 0-100."""

    def __init__(self, marks, message="Marks must be between 0 and 100"):
        self.marks = marks
        super().__init__(f"{message} (got {marks})")


def check_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError(marks)
    return marks


for m in (75, 120, -5):
    try:
        print("Accepted:", check_marks(m))
    except InvalidMarksError as e:
        print("InvalidMarksError:", e)
