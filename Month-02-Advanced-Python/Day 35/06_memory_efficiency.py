# Day 35 - Why generators are memory-efficient (measured, not just conceptual)
import sys

n = 1_000_000
as_list = [x for x in range(n)]          # stores all 1,000,000 values
as_gen = (x for x in range(n))           # stores only its state

print(f"List comprehension object size: {sys.getsizeof(as_list):>12,} bytes")
print(f"Generator expression size     : {sys.getsizeof(as_gen):>12,} bytes")

# Both give the same answer, but the generator never builds the whole collection
print("Sum via list     :", sum(as_list))
print("Sum via generator:", sum(x for x in range(n)))

# Caveat: a generator can be used only once, and has no len() or indexing
g = (x for x in range(3))
print(list(g), list(g))
try:
    len(x for x in range(3))
except TypeError as e:
    print("TypeError:", e)
