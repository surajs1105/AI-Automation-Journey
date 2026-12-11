# Python 2: Generator producing only odd numbers from 1 to 50
def odd_numbers(limit=50):
    for number in range(1, limit + 1, 2):
        yield number


odds = list(odd_numbers())
print(odds)
print("Count:", len(odds), "| Last:", odds[-1])
