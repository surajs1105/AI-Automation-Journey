# Day 34 - StopIteration: raised when the iterator has no more elements
numbers = [10, 20]
my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
try:
    print(next(my_iterator))
except StopIteration:
    print("StopIteration was raised (no more elements)")

# Handling it in a loop
my_iterator = iter(numbers)
while True:
    try:
        item = next(my_iterator)
        print(item)
    except StopIteration:
        print("All elements completed")
        break

# next() can take a default instead of raising
my_iterator = iter([1])
print(next(my_iterator, "no more"))
print(next(my_iterator, "no more"))
