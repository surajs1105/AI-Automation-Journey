# Day 35 - yield produces a value, PAUSES, remembers its state and resumes later
def demo():
    print("First step")
    yield 10
    print("Second step")
    yield 20
    print("Third step")
    yield 30


g = demo()
print(next(g))
print(next(g))
print(next(g))

try:
    next(g)                                # nothing left: generator is finished
except StopIteration:
    print("StopIteration: generator exhausted")
