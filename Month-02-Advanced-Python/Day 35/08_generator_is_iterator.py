# Day 35 - A generator is a special kind of iterator
def numbers():
    yield 10
    yield 20
    yield 30


g = numbers()
print(iter(g) is g)                          # True
print(hasattr(g, "__iter__"), hasattr(g, "__next__"))
print(next(g))
print(next(g))
print("Rest:", list(g))                      # [30]

# Compare: the same thing written as a class-based iterator needs much more code
class Numbers:
    def __init__(self):
        self.values = iter([10, 20, 30])
    def __iter__(self):
        return self
    def __next__(self):
        return next(self.values)


print(list(Numbers()), "<- same result, more code")
