# Marks helpers (from Day 24, kept in the modular structure)

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")
    return True


def calculate_average(marks):
    if not marks:
        return 0
    return sum(marks) / len(marks)
