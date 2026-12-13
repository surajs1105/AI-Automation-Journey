# Day 37 - map(function, iterable): transform every element
numbers = [1, 2, 3, 4, 5]
squares = map(lambda x: x ** 2, numbers)
print(list(squares))                    # [1, 4, 9, 16, 25]

# Increase every student's marks by 5
marks = [60, 70, 80, 90]
updated = list(map(lambda x: x + 5, marks))
print(updated)

# map() is lazy: it returns an iterator, and an iterator is used up after one pass
m = map(lambda x: x * 10, [1, 2, 3])
print(m)
print(list(m))
print(list(m))                          # [] - already exhausted
