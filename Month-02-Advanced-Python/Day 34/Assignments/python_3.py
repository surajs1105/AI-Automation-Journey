# Python 3: Handle StopIteration when the iterator is exhausted
numbers = [5, 10, 15]
it = iter(numbers)

while True:
    try:
        value = next(it)
        print("Got:", value)
    except StopIteration:
        print("Iterator exhausted - all elements processed")
        break

# Calling next() again on the exhausted iterator
try:
    next(it)
except StopIteration:
    print("StopIteration raised again: an exhausted iterator stays exhausted")
