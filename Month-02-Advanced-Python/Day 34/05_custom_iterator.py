# Day 34 - Custom iterator: __iter__() and __next__()
class MyNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1

    def __iter__(self):
        return self                      # the object is its own iterator

    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value
        else:
            raise StopIteration


numbers = MyNumbers(5)
for number in numbers:
    print(number)

# Note: this iterator is single-use - it remembers its position
print("Second loop:", list(numbers))     # [] because it is already exhausted
print("New object :", list(MyNumbers(3)))
