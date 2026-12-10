# Day 34 - iter() turns an iterable into an iterator; next() fetches the next value
numbers = [10, 20, 30, 40]
my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
