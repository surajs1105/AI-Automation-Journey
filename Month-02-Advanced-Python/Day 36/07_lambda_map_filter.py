# Day 36 - Lambda with map() and filter()
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))             # transform every element
print(squares)

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))   # keep matching elements
print(even_numbers)

# map() and filter() return iterators, so wrap them in list() to see the values
m = map(lambda x: x + 1, [1, 2, 3])
print(m)
print(list(m))
