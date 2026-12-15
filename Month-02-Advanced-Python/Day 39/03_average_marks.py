# Day 39 - Practical example: average marks with *marks
def calculate_average(*marks):
    total = sum(marks)
    count = len(marks)
    if count == 0:
        return 0
    return total / count


print(calculate_average(80, 90, 75))
print(calculate_average(60, 70, 80, 90, 100))
print(calculate_average())              # no marks -> 0
