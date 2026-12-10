# Python 4: Custom iterator that produces the numbers from 1 to 10
class OneToTen:
    def __init__(self):
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > 10:
            raise StopIteration
        value = self.current
        self.current += 1
        return value


for number in OneToTen():
    print(number)

# A general version with a limit
class Counter:
    def __init__(self, start, stop):
        self.current = start
        self.stop = stop

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.stop:
            raise StopIteration
        value = self.current
        self.current += 1
        return value


print("Counter(1, 5):", list(Counter(1, 5)))
