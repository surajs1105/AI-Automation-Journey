# Day 30 - GATE: verifying the 5 array practice questions (see Assignments/gate_answers.md)
import math

# Q1: insert 25 at index 2 in [10, 20, 30, 40, 50] -> how many elements shift?
arr = [10, 20, 30, 40, 50]
shifts = len(arr) - 2
arr.insert(2, 25)
print("Q1:", arr, "| shifted:", shifts)

# Q2: delete index 1 from [5, 10, 15, 20, 25]
arr = [5, 10, 15, 20, 25]
shifts = len(arr) - 1 - 1
arr.pop(1)
print("Q2:", arr, "| shifted:", shifts)

# Q3: max comparisons of binary search on 1000 sorted elements = floor(log2 n) + 1
print("Q3:", math.floor(math.log2(1000)) + 1)

# Q4: address of arr[7] with base 2000 and 4-byte elements
print("Q4:", 2000 + 7 * 4)

# Q5: linear search on n = 100: best, worst, average (target present, equally likely)
n = 100
print("Q5: best =", 1, "| worst =", n, "| average =", sum(range(1, n + 1)) / n)
