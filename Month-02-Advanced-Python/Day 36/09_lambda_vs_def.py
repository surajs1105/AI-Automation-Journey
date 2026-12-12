# Day 36 - Lambda vs normal function
# Lambda: one expression, returned automatically, good for short operations.
# def: multiple statements, docstrings, clearer names, better for complex logic.

square_lambda = lambda x: x * x


def classify(marks):
    """Multiple statements need def, not lambda."""
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")
    if marks >= 80:
        return "Distinction"
    if marks >= 40:
        return "Pass"
    return "Fail"


print(square_lambda(6), classify(85), classify(50), classify(20))
print("Lambda name:", square_lambda.__name__, "| def name:", classify.__name__)
# A lambda's __name__ is '<lambda>' - harder to debug in tracebacks.
