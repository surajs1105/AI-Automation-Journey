# Day 35 - Generator expressions: () instead of []
squares_list = [x * x for x in range(5)]       # list comprehension -> list
print(squares_list)

squares = (x * x for x in range(5))             # generator expression -> generator
print(squares)
print(next(squares))
print(next(squares))
print(next(squares))
print("Remaining:", list(squares))              # 9, 16
print("Exhausted:", list(squares))              # []

# Generator expressions work directly inside functions like sum()
print("Sum of squares 0..9:", sum(x * x for x in range(10)))
