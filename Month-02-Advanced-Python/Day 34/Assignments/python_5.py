# Python 5: Custom iterator that returns only even numbers from 2 to 20
class EvenNumbers:
    def __init__(self, limit=20):
        self.limit = limit
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration
        value = self.current
        self.current += 2                  # jump by 2: only even numbers
        return value


for number in EvenNumbers():
    print(number, end=" ")
print()

evens = EvenNumbers()
print("First three:", next(evens), next(evens), next(evens))
print("Sum of all evens 2..20:", sum(EvenNumbers()))      # works anywhere an iterable does
print("As a list:", list(EvenNumbers(10)))
