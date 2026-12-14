# Day 38 - Set comprehension:  {expression for item in iterable}
numbers = [1, 2, 2, 3, 4, 4, 5]
squares = {x ** 2 for x in numbers}
print(squares)                               # duplicates removed automatically

word = "programming"
letters = {ch for ch in word}
print(letters)                               # unique characters (order may vary)
print(sorted(letters))                       # sorted for a stable display

# Note: {} is an empty DICT; use set() for an empty set
print(type({}), type(set()), type({x for x in []}))
