# Day 38 - List vs dictionary vs set comprehension
data = [1, 2, 2, 3]

as_list = [x for x in data]                  # [] -> list: ordered, duplicates kept
as_dict = {x: x * x for x in data}           # {k: v} -> dict: key-value pairs
as_set = {x for x in data}                   # {v} -> set: unique, unordered

print("List:", as_list)
print("Dict:", as_dict)
print("Set :", as_set)

# Memory trick:  []  -> list  |  {key: value} -> dictionary  |  {value} -> set
# Parentheses () make a GENERATOR expression, not a tuple:
gen = (x for x in data)
print("Gen :", type(gen).__name__)
