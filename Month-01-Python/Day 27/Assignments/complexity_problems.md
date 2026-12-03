# Day 27 - Three Time Complexity Problems

## Problem 1 - O(n)
```python
for i in range(n):
    print(i)
```
One loop, n iterations, constant work each: **O(n)**.

## Problem 2 - O(n^2)
```python
for i in range(n):
    for j in range(n):
        print(i, j)
```
Inner loop runs n times for each of the n outer iterations: n x n = **O(n^2)**.

## Problem 3 - O(log n)
```python
i = n
while i > 1:
    i = i // 2
```
n, n/2, n/4, ... 1. The number of halvings is log2(n): **O(log n)**.
(For n = 64: 64 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1 = 6 iterations.)

## Bonus - why "count iterations, not loops" matters
```python
for i in range(n):
    for j in range(5):
        print(i, j)
```
There are two loops, but the inner one is fixed at 5, so total = 5n -> **O(n)**, not O(n^2).

Verified by counting in `../DSA/01_complexity_examples.py`.
