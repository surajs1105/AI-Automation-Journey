# Day 34 - Iterable vs iterator
numbers = [1, 2, 3]
print(iter(numbers))                # <list_iterator object ...>
print(next(iter(numbers)))          # 1  (a fresh iterator each time)

it = iter(numbers)
print("list has __iter__ :", hasattr(numbers, "__iter__"))
print("list has __next__ :", hasattr(numbers, "__next__"))     # False: not an iterator
print("iterator has both :", hasattr(it, "__iter__"), hasattr(it, "__next__"))

# Every iterator is an iterable: iter(iterator) returns the same object
print("iter(it) is it    :", iter(it) is it)

# A list can be iterated many times (each loop creates a new iterator)...
for _ in range(2):
    print(list(numbers))
# ...but an iterator remembers its position and is used up
print(list(it))
print(list(it))                     # [] -> exhausted
