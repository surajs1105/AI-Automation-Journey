# Day 42 - Revision of Day 38: list, dictionary and set comprehensions
numbers = [1, 2, 3, 4, 5]
squares = [x * x for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
print(squares)
print(evens)

squares_dict = {x: x * x for x in range(1, 4)}
print(squares_dict)

unique_lengths = {len(w) for w in ["apple", "fig", "kiwi", "plum"]}
print(sorted(unique_lengths))
print(["Even" if x % 2 == 0 else "Odd" for x in numbers])
