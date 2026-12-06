# Day 30 - GATE Practice: Arrays and Complexity

## Explain best, average and worst-case complexity
- **Best case:** the input for which the algorithm does the least work (minimum steps).
- **Worst case:** the input for which it does the most work (maximum steps); it gives an
  upper bound, so it is the one usually quoted (big-O).
- **Average case:** the expected work over all possible inputs (assuming a distribution).

Example, linear search on n elements:
- Best: target is the first element -> 1 comparison -> **O(1)**.
- Worst: target is last or absent -> n comparisons -> **O(n)**.
- Average: target equally likely at any position -> about (n+1)/2 comparisons -> **O(n)**.

Example, binary search: best O(1) (target is the middle element), average and worst O(log n).

## Complexity of Binary Search
**O(log n)** in the worst and average case, **O(1)** best case. Each comparison halves the
remaining range: n -> n/2 -> n/4 -> ... -> 1, which takes log2(n) halvings. The maximum
number of comparisons is floor(log2 n) + 1. Requires a **sorted** array and O(1) random access.

## 5 array-operation practice questions

**Q1.** Insert 25 at index 2 of `[10, 20, 30, 40, 50]`. How many elements shift, and what is the
complexity?
Elements 30, 40, 50 shift right: **3 shifts**; result `[10, 20, 25, 30, 40, 50]`.
Worst case (insert at index 0) shifts all n elements: **O(n)**.

**Q2.** Delete the element at index 1 of `[5, 10, 15, 20, 25]`. Result and shifts?
Elements 15, 20, 25 shift left: **3 shifts**; result `[5, 15, 20, 25]`. Complexity **O(n)**.

**Q3.** Maximum number of comparisons for binary search on a sorted array of 1000 elements?
floor(log2 1000) + 1 = 9 + 1 = **10**.

**Q4.** Base address 2000, element size 4 bytes. Address of `arr[7]`?
2000 + 7 x 4 = **2028**.

**Q5.** Linear search on n = 100: best, worst and average comparisons (target present)?
Best **1**, worst **100**, average (100 + 1) / 2 = **50.5**.

Verified in `../DSA/03_gate_array_questions.py`.

## MRO notes (from today's Python lesson)
- `D(B, C)` with `show()` in B and C: Python uses the MRO `D -> B -> C -> A -> object`, so
  B's version is found first.
- `D.mro()` returns a list; `D.__mro__` returns a tuple. The algorithm is C3 linearization.
- `super()` follows the MRO, not just the immediate parent.
