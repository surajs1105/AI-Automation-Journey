# Day 38 - Nested list comprehension: flatten a matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

flattened = [num for row in matrix for num in row]     # for each row, take each number
print(flattened)

# The equivalent loops (same order as in the comprehension)
flat = []
for row in matrix:
    for num in row:
        flat.append(num)
print(flat == flattened)

# Building a nested structure: a 3x3 multiplication table
table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(table)

# Transpose
print([[row[i] for row in matrix] for i in range(3)])
