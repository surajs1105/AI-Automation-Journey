# Day 38 - Dictionary comprehension:  {key_expr: value_expr for item in iterable}
numbers = [1, 2, 3, 4, 5]
squares = {x: x ** 2 for x in numbers}
print(squares)

names = ["Suraj", "Rahul", "Amit"]
marks = [85, 76, 92]
students = {names[i]: marks[i] for i in range(len(names))}
print(students)
print({n: m for n, m in zip(names, marks)})          # zip() is the cleaner way

# With a condition
marks = {"Suraj": 85, "Rahul": 32, "Amit": 92}
passed = {name: score for name, score in marks.items() if score >= 40}
print(passed)

# Swap keys and values
print({v: k for k, v in {"a": 1, "b": 2}.items()})
